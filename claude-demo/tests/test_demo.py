"""Gate, preservation, and filesystem regression tests using only temporary data."""
import copy
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("demo", Path(__file__).resolve().parents[1] / "scripts/demo.py")
demo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(demo)


class DemoTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "inputs").mkdir()
        (self.root / "inputs/appalachia.md").write_text("A use-case brief\n")
        (self.root / "inputs/relationship-notes-template.md").write_text("No relationship known\n")
        (self.root / "inputs/tracker-mock.csv").write_text("Tracker ID,Funder,Opportunity,Action,Notes\nT01,Example,Program,Wait,Mock\n")
        self.run = demo.init(self.root, "test-run")
        self.record = {field: field + " value" for field in demo.TEXT_FIELDS}
        self.record.update(id="P01", action="Check the route.\nKeep the trigger.",
                           unknowns=["Applicant rules", "Next opening"],
                           sources=[{"url": "https://example.org/program", "claim": "A program exists",
                                     "checked": "2020-01-01", "locator": "Program section"}])
        self.qualified = {"run_id": "test-run", "records": [self.record]}
        self.save("qualified.json", self.qualified)

    def save(self, name, value):
        (self.run / name).write_text(json.dumps(value, indent=2) + "\n")

    def approve(self, status="pass", user_reply="P01: pass; I checked the cited claim."):
        value = {"qualified_sha256": hashlib.sha256((self.run / "qualified.json").read_bytes()).hexdigest(),
                 "decisions": [{"prospect_id": "P01", "status": status, "user_reply": user_reply}]}
        self.save("source-review.json", value)
        return value

    def tracker_review(self, **changes):
        item = {"prospect_id": "P01", "proposal": "Add", "existing_row_id": "", "what_changed": "A new program"}
        item.update(changes)
        value = {"proposals": [item], "holds": [], "omitted": []}
        self.save("tracker-review.json", value)
        return value

    def test_packet_never_manufactures_or_overwrites_user_approval(self):
        demo.packet(self.run, self.root)
        self.assertFalse((self.run / "source-review.json").exists())
        self.assertIn("[ ] Pass", (self.run / "source-review.md").read_text())
        self.approve()
        before = (self.run / "source-review.json").read_bytes()
        demo.packet(self.run, self.root)
        self.assertEqual(before, (self.run / "source-review.json").read_bytes())

    def test_packet_separates_concise_replay_brief_from_full_evidence(self):
        metadata = json.loads((self.run / "run.json").read_text())
        metadata["mode"] = "replay"
        self.save("run.json", metadata)
        self.approve()
        approval = (self.run / "source-review.json").read_bytes()
        demo.packet(self.run, self.root)
        brief = (self.run / "decision-brief.md").read_text()
        review = (self.run / "source-review.md").read_text()
        self.assertIn("**REPLAY: saved example, display only.**", brief)
        self.assertIn("| ID | Funder | Next action |", brief)
        self.assertIn("[source-review.md](source-review.md)", brief)
        self.assertNotIn("SHA-256", brief)
        self.assertNotIn(self.record["sources"][0]["claim"], brief)
        for field in ("fit", "funding_level", "relationship"):
            self.assertIn(self.record[field], brief)
        for artifact in (brief, review):
            self.assertIn("Unknowns:\n\n- Applicant rules\n- Next opening", artifact)
        for field in demo.TEXT_FIELDS:
            self.assertIn(self.record[field], review)
        for value in self.record["sources"][0].values():
            self.assertIn(value, review)
        self.assertIn("Evidence:\n\n- https://example.org/program", review)
        self.assertIn("Checked: 2020-01-01\n\n  Locator: Program section", review)
        self.assertIn("SHA-256", review)
        self.assertIn("[ ] Pass", review)
        self.assertLess(len(brief), len(review))
        self.assertEqual(approval, (self.run / "source-review.json").read_bytes())

    def test_missing_review_and_missing_user_reply_block_proposals(self):
        self.tracker_review()
        with self.assertRaises(ValueError):
            demo.propose(self.run, self.root)
        review = self.approve(user_reply=" ")
        with self.assertRaisesRegex(ValueError, "user_reply"):
            demo.propose(self.run, self.root)
        del review["decisions"][0]["user_reply"]
        self.save("source-review.json", review)
        with self.assertRaisesRegex(ValueError, "user_reply"):
            demo.propose(self.run, self.root)

    def test_stale_approval_blocks_changed_qualified_file(self):
        self.approve()
        self.tracker_review()
        self.qualified["records"][0]["action"] = "Changed next action"
        self.save("qualified.json", self.qualified)
        with self.assertRaisesRegex(ValueError, "stale"):
            demo.propose(self.run, self.root)
        self.assertFalse((self.run / "proposed-rows.csv").exists())

    def test_duplicate_qualified_and_review_ids_are_rejected(self):
        self.qualified["records"].append(copy.deepcopy(self.record))
        self.save("qualified.json", self.qualified)
        with self.assertRaisesRegex(ValueError, "Duplicate prospect"):
            demo.validate(self.run, self.root)
        self.qualified["records"].pop()
        self.save("qualified.json", self.qualified)
        review = self.approve()
        review["decisions"].append(copy.deepcopy(review["decisions"][0]))
        self.save("source-review.json", review)
        self.tracker_review()
        with self.assertRaisesRegex(ValueError, "repeated"):
            demo.propose(self.run, self.root)

    def test_missing_and_unknown_review_ids_are_rejected(self):
        self.tracker_review()
        for decisions in ([], [{"prospect_id": "P99", "status": "pass", "user_reply": "Pass"}]):
            review = self.approve()
            review["decisions"] = decisions
            self.save("source-review.json", review)
            with self.assertRaises(ValueError):
                demo.propose(self.run, self.root)

    def test_actions_and_substantive_fields_are_preserved(self):
        self.approve()
        self.tracker_review()
        demo.propose(self.run, self.root)
        with (self.run / "proposed-rows.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 1)
        mappings = {"Use Case": "use_case", "Funder": "funder", "Opportunity": "opportunity",
                    "Description & Fit": "fit", "Verified support type": "support_type",
                    "Funding level": "funding_level", "Access path": "access", "Timing": "timing",
                    "Relationship status": "relationship", "Action": "action", "Why Review": "why_review"}
        for header, field in mappings.items():
            self.assertEqual(rows[0][header], self.record[field])
        self.assertEqual(rows[0]["Unresolved requirements"], "Applicant rules\nNext opening")
        self.assertIn("https://example.org/program | A program exists | checked 2020-01-01", rows[0]["Source"])
        before = (self.run / "proposed-rows.csv").read_bytes()
        demo.propose(self.run, self.root)
        self.assertEqual(before, (self.run / "proposed-rows.csv").read_bytes())

    def test_tracker_reviewer_cannot_override_action(self):
        self.approve()
        self.tracker_review(action="Contact the funder")
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            demo.propose(self.run, self.root)

    def test_update_must_identify_existing_tracker_row(self):
        self.approve()
        self.tracker_review(proposal="Update", existing_row_id="T99")
        with self.assertRaisesRegex(ValueError, "current tracker ID"):
            demo.propose(self.run, self.root)
        self.tracker_review(proposal="Update", existing_row_id="T01")
        demo.propose(self.run, self.root)
        self.assertIn("Update,T01", (self.run / "proposed-rows.csv").read_text())

    def test_two_proposals_cannot_update_the_same_tracker_row(self):
        other = copy.deepcopy(self.record)
        other["id"] = "P02"
        self.qualified["records"].append(other)
        self.save("qualified.json", self.qualified)
        review = self.approve()
        review["decisions"].append({"prospect_id": "P02", "status": "pass", "user_reply": "P02: pass."})
        self.save("source-review.json", review)
        tracker = self.tracker_review(proposal="Update", existing_row_id="T01")
        other_proposal = copy.deepcopy(tracker["proposals"][0])
        other_proposal["prospect_id"] = "P02"
        tracker["proposals"].append(other_proposal)
        self.save("tracker-review.json", tracker)
        with self.assertRaisesRegex(ValueError, "same tracker row"):
            demo.propose(self.run, self.root)
        self.assertFalse((self.run / "proposed-rows.csv").exists())

    def test_tracker_partition_rejects_unpassed_missing_and_duplicate_ids(self):
        self.approve(status="hold")
        self.tracker_review()
        with self.assertRaisesRegex(ValueError, "only passed"):
            demo.propose(self.run, self.root)
        self.approve()
        self.save("tracker-review.json", {"proposals": [], "holds": [], "omitted": []})
        with self.assertRaisesRegex(ValueError, "missing passed"):
            demo.propose(self.run, self.root)
        review = self.tracker_review()
        review["holds"] = [{"prospect_id": "P01", "reason": "Need evidence"}]
        self.save("tracker-review.json", review)
        with self.assertRaisesRegex(ValueError, "exactly once"):
            demo.propose(self.run, self.root)

    def test_holds_and_omissions_produce_no_tracker_rows(self):
        self.approve()
        self.save("tracker-review.json", {"proposals": [], "holds": [{"prospect_id": "P01", "reason": "Conflict"}], "omitted": []})
        demo.propose(self.run, self.root)
        self.assertEqual((self.run / "proposed-rows.csv").read_text().count("\n"), 1)
        self.assertIn("Conflict", (self.run / "holds.md").read_text())

    def test_outputs_never_overwrite_changed_user_artifact(self):
        self.approve()
        self.tracker_review()
        (self.run / "proposed-rows.csv").write_text("User-edited artifact\n")
        with self.assertRaisesRegex(ValueError, "Refusing to overwrite"):
            demo.propose(self.run, self.root)
        self.assertEqual((self.run / "proposed-rows.csv").read_text(), "User-edited artifact\n")
        self.assertFalse((self.run / "holds.md").exists())

    def test_init_rejects_traversal_duplicate_ids_and_symlink_run(self):
        for run_id in ("../escape", "a/b", ".hidden", "a" * 81, "test-run"):
            with self.assertRaises(ValueError):
                demo.init(self.root, run_id)
        (self.root / "runs/linked").symlink_to(self.run, target_is_directory=True)
        with self.assertRaises(ValueError):
            demo.init(self.root, "linked")
        with self.assertRaises(ValueError):
            demo.validate(self.root / "runs/linked", self.root)
        with self.assertRaises(ValueError):
            demo.validate(self.root / "runs/../runs/test-run", self.root)

    def test_private_notes_and_replay_mode(self):
        (self.root / "private").mkdir()
        (self.root / "private/relationship-notes.md").write_text("Current context\n")
        run = demo.init(self.root, "replay-run", mode="replay")
        self.assertEqual((run / "relationship-notes.md").read_text(), "Current context\n")
        self.assertEqual(json.loads((run / "run.json").read_text())["mode"], "replay")

    def test_replay_cannot_create_proposals_even_with_review_json(self):
        metadata = json.loads((self.run / "run.json").read_text())
        metadata["mode"] = "replay"
        self.save("run.json", metadata)
        self.approve()
        self.tracker_review()
        demo.packet(self.run, self.root)
        with self.assertRaisesRegex(ValueError, "display-only"):
            demo.propose(self.run, self.root)
        self.assertFalse((self.run / "proposed-rows.csv").exists())

    def test_malformed_and_future_evidence_rejected(self):
        variants = [dict(self.record, sources=[]), dict(self.record, unknowns="unknown"),
                    dict(self.record, use_case=""), dict(self.record, action=[])]
        for variant in variants:
            self.save("qualified.json", {"run_id": "test-run", "records": [variant]})
            with self.assertRaises(ValueError):
                demo.validate(self.run, self.root)
        self.record["sources"][0]["checked"] = "2999-01-01"
        self.save("qualified.json", self.qualified)
        with self.assertRaisesRegex(ValueError, "future"):
            demo.validate(self.run, self.root)

    def test_empty_research_is_valid_without_manufactured_prospects(self):
        self.qualified["records"] = []
        self.save("qualified.json", self.qualified)
        demo.packet(self.run, self.root)
        self.assertIn("No qualified prospects", (self.run / "decision-brief.md").read_text())
        self.assertFalse((self.run / "source-review.json").exists())

    def test_preflight_enforces_research_tool_boundaries(self):
        agents = self.root / ".claude/agents"
        agents.mkdir(parents=True)
        commands = self.root / ".claude/commands"
        commands.mkdir()
        (commands / "prospect-demo.md").write_text("Command\n")
        for name, tools in (("prospect-finder", "WebSearch, WebFetch"),
                            ("funding-reviewer", "WebSearch, WebFetch"), ("tracker-reviewer", "Read")):
            (agents / (name + ".md")).write_text(f"---\nname: {name}\ntools: {tools}\n---\n")
        demo.check(self.root)
        (agents / "tracker-reviewer.md").write_text("---\ntools: Read, WebSearch\n---\n")
        with self.assertRaisesRegex(ValueError, "tools must be"):
            demo.check(self.root)


if __name__ == "__main__":
    unittest.main()
