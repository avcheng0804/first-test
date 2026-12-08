"""Fictional intake mechanics; no live retrieval, source truth, or human gates."""
import copy
from contextlib import redirect_stderr, redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch


REPO = Path(__file__).resolve().parents[1]
FIXTURE = REPO / "tests/fixtures/intake/scoped-mock.json"


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


intake = module("prepare_intake", "prepare_intake.py")
run_tools = module("intake_run_tools", "run_tools.py")


class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True, capture_output=True)
        (self.root / ".gitignore").write_text("work/\n", encoding="utf-8")
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.input = self.root / "scoped-intake.json"
        self.out = self.root / "work/pilot-inputs/new-intake"

    def prepare(self):
        self.input.write_text(json.dumps(self.data), encoding="utf-8")
        return intake.prepare(self.input, self.out, repo_root=self.root)

    def host_retrieved(self):
        self.data["retrieval"]["mode"] = "host_retrieved"
        self.data["context"]["availability"] = "supplied"
        for read in self.data["retrieval"]["reads"]:
            read["service"] = "drive" if read["id"] == "read-design" else "slack"

    def unavailable(self):
        self.data["retrieval"]["mode"] = "unavailable"
        self.data["context"] = {"public_safe": True, "availability": "unavailable", "records": []}
        self.data["retrieval"]["reads"] = [self.data["retrieval"]["reads"][-1]]
        self.data["retrieval"]["limitations"] = ["The requested source was inaccessible."]
        for coverage in self.data["coverage"].values():
            coverage.update(status="unavailable", record_ids=[], reason="The requested source was inaccessible.")

    def test_successful_compatible_context_and_preserved_status(self):
        self.host_retrieved()
        receipt = self.prepare()
        context = json.loads((self.out / "context.json").read_text())
        self.assertEqual(context, self.data["context"])
        run_tools.validate_context(context)
        self.assertEqual(context["records"][1]["status"], "proposed introduction, not completed")
        self.assertEqual(receipt["status"], "prepared")
        self.assertEqual(receipt["intake"]["retrieval"]["reads"], self.data["retrieval"]["reads"])
        self.assertIn("failed", (self.out / "intake-review.md").read_text())
        self.assertIn("No delivery budget or confirmed dates", (self.out / "intake-review.md").read_text())

    def test_public_file_is_only_attested_brief_with_no_private_canaries(self):
        self.prepare()
        brief = (self.out / "public-brief.md").read_text()
        self.assertEqual(brief, self.data["public_brief"]["text"])
        self.assertNotIn("PRIVATE_INTAKE_", brief)
        self.assertNotIn("Mira Example", brief)
        receipt = (self.out / "intake-receipt.json").read_text()
        for canary in ("PERSON", "LIMIT", "EXCERPT", "LOCATOR"):
            self.assertIn(f"PRIVATE_INTAKE_{canary}_CANARY", receipt)
        self.assertIn("not semantically sanitized", receipt)

    def test_exported_files_initialize_run_and_keep_finder_packet_public(self):
        self.prepare()
        shutil.copytree(REPO / "config", self.root / "config")
        shutil.copytree(REPO / "schemas", self.root / "schemas")
        tracker = self.root / "fictional-tracker.csv"
        tracker.write_text("Row ID,Prospect ID\n", encoding="utf-8")
        capabilities = self.root / "fictional-capabilities.json"
        capabilities.write_text(json.dumps({"fresh_agents": True, "web": True,
                                           "host": "Fictional mechanics test only"}), encoding="utf-8")
        run = self.root / "work/runs/fixture"
        with patch.object(run_tools, "ROOT", self.root):
            run_tools.init(run, self.out / "public-brief.md", tracker, capabilities,
                           self.out / "context.json", fixture=True, date="2026-12-08")
            run_tools.prepare(run, "prospect-finder")
        packet = (self.root / "work/active/prospect-finder/packet.json").read_text()
        self.assertNotIn("PRIVATE_INTAKE_", packet)
        self.assertNotIn("Mira Example", packet)
        self.assertNotIn("Fictional scoped partner discussion", packet)
        self.assertNotIn("intake-receipt", packet)
        self.assertIn("Coastal learning pilot", packet)

    def test_missing_or_unknown_coverage_ids_rejected(self):
        for ids in ([], ["missing-note"]):
            with self.subTest(ids=ids):
                candidate = copy.deepcopy(self.data)
                candidate["coverage"]["relationships"]["record_ids"] = ids
                with self.assertRaisesRegex(intake.IntakeError, "record IDs|unknown records"):
                    intake.validate(candidate)

    def test_unknown_read_ids_rejected(self):
        self.data["retrieval"]["reads"][0]["record_ids"] = ["missing-note"]
        with self.assertRaisesRegex(intake.IntakeError, "unknown records"):
            self.prepare()
        self.assertFalse(self.out.exists())

    def test_host_failed_only_grounding_rejected(self):
        self.host_retrieved()
        self.data["retrieval"]["reads"][1]["status"] = "failed"
        with self.assertRaisesRegex(intake.IntakeError, "successful read receipt"):
            self.prepare()
        self.assertFalse(self.out.exists())

    def test_host_grounding_covers_unused_records_too(self):
        self.host_retrieved()
        self.data["coverage"]["relationships"] = {"status": "unavailable", "record_ids": [], "reason": "Fictional test gap."}
        self.data["retrieval"]["reads"][1]["record_ids"] = []
        with self.assertRaisesRegex(intake.IntakeError, "successful read receipt"):
            self.prepare()

    def test_honest_unavailable_mode(self):
        self.unavailable()
        self.prepare()
        context = json.loads((self.out / "context.json").read_text())
        self.assertEqual(context["availability"], "unavailable")
        self.assertEqual(context["records"], [])
        run_tools.validate_context(context)
        self.assertIn("requested source was inaccessible", (self.out / "intake-review.md").read_text())

    def test_unavailable_cannot_claim_success_or_records(self):
        self.unavailable()
        self.data["retrieval"]["reads"][0]["status"] = "success"
        with self.assertRaisesRegex(intake.IntakeError, "cannot claim successful reads"):
            intake.validate(self.data)
        self.data["retrieval"]["reads"][0]["status"] = "failed"
        self.data["context"]["records"] = json.loads(FIXTURE.read_text())["context"]["records"]
        with self.assertRaisesRegex(intake.IntakeError, "cannot contain records"):
            intake.validate(self.data)

    def test_blockers_create_review_and_receipt_without_runnable_files(self):
        self.data["blockers"] = ["The permitted public scope is unresolved."]
        receipt = self.prepare()
        self.assertEqual(receipt["status"], "blocked")
        self.assertEqual(receipt["exports"], [])
        self.assertEqual({p.name for p in self.out.iterdir()}, {"intake-review.md", "intake-receipt.json"})
        self.assertIn(self.data["blockers"][0], (self.out / "intake-review.md").read_text())

    def test_existing_nonempty_or_empty_destinations_are_never_overwritten(self):
        self.prepare()
        previous = {p.name: p.read_bytes() for p in self.out.iterdir()}
        self.data["public_brief"]["text"] = "A different brief."
        with self.assertRaisesRegex(intake.IntakeError, "already exists"):
            self.prepare()
        self.assertEqual(previous, {p.name: p.read_bytes() for p in self.out.iterdir()})
        self.out = self.root / "work/empty"
        self.out.mkdir()
        with self.assertRaisesRegex(intake.IntakeError, "already exists"):
            self.prepare()

    def test_tracker_source_tags_rejected(self):
        for field in ("source", "source_kind", "evidence_kind", "category"):
            for tag in ("opportunity_tracker", "Prospect Tracker", "opportunity_tracker_snapshot"):
                with self.subTest(field=field, tag=tag):
                    candidate = copy.deepcopy(self.data)
                    candidate["context"]["records"][0][field] = tag
                    with self.assertRaisesRegex(intake.IntakeError, "trackers are not intake evidence"):
                        intake.validate(candidate)
        self.data["retrieval"]["reads"][0]["source_kind"] = "prospect_tracker"
        with self.assertRaisesRegex(intake.IntakeError, "trackers are not intake evidence"):
            self.prepare()

    def test_missing_review_attestation_and_mislabeled_mock_rejected(self):
        self.data["public_brief"]["reviewed_for_discovery"] = False
        with self.assertRaisesRegex(intake.IntakeError, "review attestation required"):
            intake.validate(self.data)
        self.data["public_brief"]["reviewed_for_discovery"] = True
        self.data["retrieval"]["mode"] = "supplied"
        with self.assertRaisesRegex(intake.IntakeError, "disagree"):
            intake.validate(self.data)

    def test_schema_types_duplicates_and_nonreviewed_reasons(self):
        mutations = (
            lambda d: d.update(version=True),
            lambda d: d["context"]["records"].append(copy.deepcopy(d["context"]["records"][0])),
            lambda d: d["retrieval"]["reads"].append(copy.deepcopy(d["retrieval"]["reads"][0])),
            lambda d: d["context"]["records"][0].update(observed_at="yesterday"),
            lambda d: d["coverage"]["partner_demand"].update(reason=" "),
            lambda d: d["context"].update(raw_connector_dump={"private": "payload"}),
            lambda d: d["retrieval"].update(reads={}),
        )
        for mutate in mutations:
            candidate = copy.deepcopy(self.data)
            mutate(candidate)
            with self.subTest(candidate=candidate), self.assertRaises(intake.IntakeError):
                intake.validate(candidate)

    def test_output_restricted_to_ignored_work_and_symlink_escapes_rejected(self):
        self.out = self.root / "published-intake"
        with self.assertRaisesRegex(intake.IntakeError, "under repository work"):
            self.prepare()
        (self.root / "work").mkdir()
        (self.root / "work/link").symlink_to(self.root, target_is_directory=True)
        self.out = self.root / "work/link/escaped"
        with self.assertRaisesRegex(intake.IntakeError, "under repository work"):
            self.prepare()
        self.out = self.root / "work/new"
        (self.root / ".gitignore").write_text("")
        with self.assertRaisesRegex(intake.IntakeError, "gitignore"):
            self.prepare()

    def test_duplicate_json_keys_rejected_before_output(self):
        self.input.write_text('{"version": 1, "version": 1}')
        with self.assertRaisesRegex(intake.IntakeError, "Duplicate JSON field"):
            intake.prepare(self.input, self.out, repo_root=self.root)
        self.assertFalse(self.out.exists())

    def test_each_output_write_failure_leaves_no_prepared_receipt_or_exports(self):
        original_write = Path.write_text
        for filename in ("intake-receipt.json", "intake-review.md", "context.json", "public-brief.md"):
            def failing_write(path, *args, **kwargs):
                if path.name == filename:
                    # Simulate a partial write, not just a failure before creation.
                    original_write(path, "partial output", encoding="utf-8")
                    raise OSError("Fictional export failure")
                return original_write(path, *args, **kwargs)

            with self.subTest(filename=filename), patch.object(Path, "write_text", failing_write):
                with self.assertRaisesRegex(OSError, "Fictional export failure"):
                    self.prepare()
            self.assertFalse(self.out.exists())
            self.assertEqual(list(self.out.parent.iterdir()), [])

    def test_publish_failure_leaves_no_prepared_receipt_or_exports(self):
        with patch.object(intake.os, "replace", side_effect=OSError("Fictional publish failure")):
            with self.assertRaisesRegex(OSError, "Fictional publish failure"):
                self.prepare()
        self.assertFalse(self.out.exists())
        self.assertEqual(list(self.out.parent.iterdir()), [])

    def test_effective_git_unignore_overrides_are_rejected_before_writing(self):
        policies = (
            "work/\n!work/\n",
            "work/*\n!work/pilot-inputs/\nwork/pilot-inputs/*\n!work/pilot-inputs/new-intake/\n"
            "work/pilot-inputs/new-intake/*\n!work/pilot-inputs/new-intake/intake-receipt.json\n",
        )
        for policy in policies:
            with self.subTest(policy=policy):
                (self.root / ".gitignore").write_text(policy)
                with self.assertRaisesRegex(intake.IntakeError, "effective Git rules"):
                    self.prepare()
                self.assertFalse((self.root / "work").exists())

    def test_tracked_private_output_path_is_rejected_even_if_currently_absent(self):
        self.out.mkdir(parents=True)
        private_file = self.out / "intake-receipt.json"
        private_file.write_text("Fictional tracked placeholder")
        subprocess.run(["git", "-C", str(self.root), "add", "-f", str(private_file)],
                       check=True, capture_output=True)
        private_file.unlink()
        self.out.rmdir()
        with self.assertRaisesRegex(intake.IntakeError, "effective Git rules"):
            self.prepare()
        self.assertFalse(self.out.exists())

    def test_git_check_failure_does_not_create_output_or_initialize_repository(self):
        shutil.rmtree(self.root / ".git")
        with self.assertRaisesRegex(intake.IntakeError, "existing Git repository"):
            self.prepare()
        self.assertFalse((self.root / ".git").exists())
        self.assertFalse((self.root / "work").exists())

    def test_cli_reports_prepared_blocked_and_invalid_without_tracebacks(self):
        for name, expected in (("ready", 0), ("blocked", 1), ("invalid", 2)):
            self.data["blockers"] = [] if name == "ready" else ["Fictional scope blocker."]
            if name == "invalid":
                self.data["public_brief"]["reviewed_for_discovery"] = False
            self.input.write_text(json.dumps(self.data), encoding="utf-8")
            output, errors = io.StringIO(), io.StringIO()
            with patch.object(intake, "ROOT", self.root), redirect_stdout(output), redirect_stderr(errors):
                result = intake.main([str(self.input), "--out", f"work/{name}"])
            self.assertEqual(result, expected)
            self.assertNotIn("Traceback", output.getvalue() + errors.getvalue())
            if name == "blocked":
                self.assertIn("no runnable brief", output.getvalue())
                self.assertFalse((self.root / "work/blocked/context.json").exists())


if __name__ == "__main__":
    unittest.main()
