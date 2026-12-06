"""Synthetic mechanics, not claims about live research, source truth or human behavior."""
import copy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
FIXTURES = REPO / "tests/fixtures/v2"
spec = importlib.util.spec_from_file_location("run_tools", REPO / "scripts/run_tools.py")
rt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rt)


class Mechanics(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root, rt.ROOT = rt.ROOT, self.root
        shutil.copytree(REPO / "config", self.root / "config")
        shutil.copytree(REPO / "schemas", self.root / "schemas")
        shutil.copytree(FIXTURES, self.root / "inputs")
        self.run = self.root / "work/runs/test"
        rt.init(self.run, self.root / "inputs/public-brief.md", self.root / "inputs/tracker.csv",
                self.root / "inputs/capabilities.json", self.root / "inputs/context.json", fixture=True, date="2026-12-06")
        self.serial = 0

    def tearDown(self):
        rt.ROOT = self.old_root
        self.temp.cleanup()

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, indent=2))
        return path

    def invoke(self, role, result=None, selected=None, mutate_review=None, mutate_output=None, budget_class="routine", no_retrieval_reason=None):
        rt.prepare(self.run, role, selected, budget_class, no_retrieval_reason)
        slot = self.root / "work/active" / role
        packet = rt.read(slot / "packet.json")
        opens = 0
        if "reviewer" in role and role not in {"funding-reviewer", "tracker-reviewer"} or role == "source-checker":
            reviews = []
            state = rt.load(self.run)
            records, _, kinds = rt.index_records(state["cases"])
            for target, fp in packet["targets"].items():
                checks = []
                if role == "source-checker":
                    for eid in rt.closure(state["cases"], target):
                        if kinds[eid] == "evidence":
                            checks.append({"evidence_id": eid, "retrieval": records[eid]["retrieval"], "opened_at": "2026-12-06", "locator": records[eid]["locator"], "supported_scope": "Synthetic source scope", "observation": "Synthetic verification"})
                            opens += records[eid]["retrieval"] != "supplied"
                review = {"target_id": target, "fingerprint": fp, "verdict": "pass", "findings": [], "checked_sources": checks}
                if mutate_review:
                    mutate_review(review)
                reviews.append(review)
            output = {"reviews": reviews, "usage": {"queries": 0, "open_attempts": opens}, "limits": []}
        else:
            output = {"result": result, "usage": {"queries": 1 if role == "prospect-finder" else 0, "open_attempts": 0}, "limits": []}
        if mutate_output:
            mutate_output(output, packet, rt.load(self.run))
        self.write(slot / "output.json", output)
        self.serial += 1
        receipt = {"agent_id": f"fixture-agent-{self.serial}", "fresh": True, "mode": "fixture", "dispatch_ref": "fixture harness", "completed_at": "2026-12-06T00:00:00Z", "packet_fingerprint": rt.digest(packet), "budget_class": budget_class}
        self.write(self.root / "receipt.json", receipt)
        return rt.ingest(self.run, role, self.root / "receipt.json")

    def qualified(self):
        self.invoke("prospect-finder", {"queries": ["synthetic coastal funding"], "source_clusters": ["official offer", "award record"], "candidates": [{"id": "candidate-one", "funder": "Synthetic Aurora Fund", "evidence_basis": "verified_current_offer", "source_refs": ["https://example.org/aurora/current-offer"]}], "unverified_leads": [], "gaps": ["Discovery is bounded"], "limits": ["Synthetic only"]})
        self.invoke("coverage-reviewer")
        self.invoke("context-researcher", {"availability": "mock", "records": [{"id": "ctx-one", "source_ids": ["note-one"], "statement": "User reported grant; no invitation", "observed_at":"2026-12-06", "event_date":"unknown", "status":"user_reported_grant", "limits":"Synthetic only"}], "limits": []})
        bundle = rt.read(FIXTURES / "cases.json")
        bundle["need"] = rt.load(self.run)["manifest"]["public_need"]
        self.invoke("funding-reviewer", bundle)

    def checked(self):
        self.qualified()
        self.invoke("source-checker")
        self.invoke("qualification-reviewer")

    def human(self, gate, target, choice, reply=None, mode="fixture"):
        state = rt.load(self.run)
        role = "reconciliation-reviewer" if gate == "tracker" else "qualification-reviewer"
        event = {"mode": mode, "gate": gate, "target_id": target, "decision": choice, "reply": reply or choice.replace("_", " "), "attribution": "Synthetic person", "host_event_ref": "fixture-event", "observed_at": "2026-12-06", "displayed_scope": "Synthetic exact decision and links or field patch", "fingerprint": rt.target_fp(state, role, target)}
        self.write(self.root / "human.json", event)
        return rt.human(self.run, self.root / "human.json")

    def source_passes(self):
        self.checked()
        for did in ("d-offer", "d-award"):
            self.human("source", did, "evidence_matches")

    def proposal(self):
        state = rt.load(self.run)
        decision = rt.decisions(state["cases"])["d-offer"]
        old = state["manifest"]["tracker"]["rows"][0]
        return {"id": "proposal-one", "kind": "Update", "target_row_id": "SYN-001", "decision_id": "d-offer", "decision_fingerprint": rt.material_fp(state, "d-offer"), "tracker_fingerprint": rt.digest(state["manifest"]["tracker"]), "match_basis": "Same synthetic funder; retain historical purpose and add dated access", "Action": decision["Action"], "Why Review": decision["Why Review"], "changes": {field: {"old": old.get(field), "new": value, "reason": "Current source-reviewed decision", "decision_refs": ["d-offer"]} for field, value in {"Access path": "Published question route checked 2026-12-06", "Action": decision["Action"], "Why Review": decision["Why Review"]}.items()}}

    def reconciliation(self, proposals, ids=None):
        state = rt.load(self.run)
        ids = ids or list(rt.decisions(state["cases"]))
        dispositions = []
        for key in ids:
            base = {"decision_id": key, "decision_fingerprint": rt.material_fp(state, key), "tracker_fingerprint": rt.digest(state["manifest"]["tracker"]), "reason": "Synthetic reconciliation"}
            proposal = next((p for p in proposals if p["decision_id"] == key), None)
            base.update({"kind": "proposal", "proposal_id": proposal["id"]} if proposal else {"kind": "unchanged", "row_id": "SYN-002"})
            dispositions.append(base)
        return {"input_scope": ids, "proposals": proposals, "dispositions": dispositions}

    def test_full_fixture_path_and_readable_projections(self):
        self.source_passes()
        self.invoke("tracker-reviewer", self.reconciliation([self.proposal()]))
        self.invoke("reconciliation-reviewer")
        self.human("tracker", "proposal-one", "accept")
        rt.render(self.run)
        status = rt.status(self.run)
        self.assertEqual(status["mode"], "fixture")
        self.assertTrue(status["proposals"][0]["accepted"])
        self.assertEqual(status["invocations_recorded"], 8)
        self.assertEqual(len(status["dispositions"]), 2)
        self.assertEqual(status["missing_dispositions"], [])
        human_view = (self.run / "views/source-review.md").read_text()
        self.assertIn("Evidence matches (fixture)", human_view)
        self.assertNotIn(rt.material_fp(rt.load(self.run), "d-offer"), human_view)
        self.assertIn("Offered support (not an award)", (self.run / "views/qualified.csv").read_text())
        self.assertIn("Historical 2020 equipment grant", (self.run / "views/tracker-review.md").read_text())
        self.assertFalse((self.run / "views/applied-tracker.csv").exists())
        self.assertTrue(list((self.run / "revisions").glob("invocation-*.json")))

    def test_public_packets_exclude_context_tracker_and_expected_results(self):
        rt.prepare(self.run, "prospect-finder")
        packet = (self.root / "work/active/prospect-finder/packet.json").read_text()
        self.assertNotIn("SYNTHETIC_CONTEXT_CANARY", packet)
        self.assertNotIn("Historical 2020 equipment grant", packet)
        self.assertNotIn("expected_useful_moves", packet)
        rt.abandon(self.run, "prospect-finder")
        self.qualified()
        rt.prepare(self.run, "source-checker")
        packet = (self.root / "work/active/source-checker/packet.json").read_text()
        self.assertNotIn("Historical 2020 equipment grant", packet)

    def test_stage_and_slot_guards(self):
        with self.assertRaisesRegex(rt.Blocked, "Discovery output"):
            rt.prepare(self.run, "funding-reviewer")
        rt.prepare(self.run, "prospect-finder")
        with self.assertRaisesRegex(rt.Blocked, "slot occupied"):
            rt.prepare(self.run, "prospect-finder")
        rt.abandon(self.run, "prospect-finder")
        self.qualified()
        with self.assertRaisesRegex(rt.Blocked, "No decisions|evidence decisions"):
            rt.prepare(self.run, "tracker-reviewer")

    def test_action_change_invalidates_only_affected_downstream(self):
        self.source_passes()
        self.invoke("tracker-reviewer", self.reconciliation([self.proposal()]))
        self.invoke("reconciliation-reviewer")
        self.human("tracker", "proposal-one", "accept")
        state = rt.load(self.run)
        rt.decisions(state["cases"])["d-offer"]["Action"] = "Ask the Manager a materially different question."
        rt.store(self.run, "cases.json", state["cases"])
        after = rt.load(self.run)
        self.assertTrue(rt.source_ready(self.run, after, "d-offer"))
        self.assertFalse(rt.reviewed(self.run, after, "qualification-reviewer", "d-offer"))
        self.assertFalse(rt.source_passed(self.run, after, "d-offer"))
        self.assertTrue(rt.gate_current(self.run, after, "source", "d-award"))
        self.assertFalse(rt.source_passed(self.run, after, "d-award"))
        self.invoke("qualification-reviewer")
        self.assertTrue(rt.source_passed(self.run, rt.load(self.run), "d-award"))
        self.assertFalse(rt.status(self.run)["proposals"][0]["accepted"])
        with self.assertRaisesRegex(rt.Blocked, "source decision|stale"):
            rt.validate_proposals(self.run, after)

    def test_shared_evidence_and_unrelated_dependency_closures(self):
        self.source_passes()
        state = rt.load(self.run)
        first = rt.material_fp(state, "d-offer")
        other = rt.material_fp(state, "d-award")
        state["cases"]["cases"][0]["evidence"][0]["passage"] = "Changed substantive source meaning"
        self.assertNotEqual(first, rt.material_fp(state, "d-offer"))
        self.assertEqual(other, rt.material_fp(state, "d-award"))
        self.assertFalse(rt.source_ready(self.run, state, "d-offer"))
        state["cases"]["cases"][1]["claims"][0]["deps"].append("e-offer")
        shared = rt.material_fp(state, "d-award")
        state["cases"]["cases"][0]["evidence"][0]["passage"] = "Another changed meaning"
        self.assertNotEqual(shared, rt.material_fp(state, "d-award"))

    def test_actual_context_dependency_invalidates_affected_decision(self):
        self.qualified()
        state = rt.load(self.run)
        state["cases"]["cases"][0]["evidence"][0]["context_ref"] = "ctx-one"
        first, other = rt.material_fp(state, "d-offer"), rt.material_fp(state, "d-award")
        state["manifest"]["context_input"]["records"][0]["statement"] = "Corrected supplied note: no existing grant confirmed"
        self.assertNotEqual(first, rt.material_fp(state, "d-offer"))
        self.assertEqual(other, rt.material_fp(state, "d-award"))

    def test_exact_owner_text_missing_target_empty_and_history_patch_guards(self):
        self.source_passes()
        base = self.proposal()
        mutations = [lambda p: p.update({"Action": "TR invented action"}), lambda p: p.update({"target_row_id": "missing"}), lambda p: p.update({"changes": {}}), lambda p: p["changes"].update({"Opportunity": {"old": "Historical 2020 equipment grant", "new": "Closed unsolicited access", "reason": "Wrongly replace purpose", "decision_refs": ["d-offer"]}}), lambda p: p["changes"]["Access path"].update({"old": "wrong old value"})]
        for mutate in mutations:
            with self.subTest(mutate=mutate):
                state = rt.load(self.run)
                proposal = copy.deepcopy(base)
                mutate(proposal)
                state["proposals"] = self.reconciliation([proposal])
                with self.assertRaises(rt.Blocked):
                    rt.validate_proposals(self.run, state)
        state = rt.load(self.run)
        state["proposals"] = self.reconciliation([base, copy.deepcopy(base)])
        with self.assertRaisesRegex(rt.Blocked, "[Dd]uplicate"):
            rt.validate_proposals(self.run, state)

    def test_failed_independent_open_and_rejected_attempt_are_recorded(self):
        self.qualified()
        with self.assertRaisesRegex(rt.Blocked, "failed/cache/unopened"):
            self.invoke("source-checker", mutate_review=lambda r: r["checked_sources"][0].update({"retrieval": "failed"}))
        m = rt.load(self.run)["manifest"]
        self.assertEqual(len(m["invocations"]), 5)
        self.assertEqual(m["invocations"][-1]["disposition"], "rejected")
        self.assertEqual(m["invocations"][-1]["usage"]["open_attempts"], 2)
        self.assertFalse(rt.source_ready(self.run, rt.load(self.run), "d-offer"))

    def test_real_and_fixture_human_provenance_and_ambiguity(self):
        self.checked()
        with self.assertRaisesRegex(rt.Blocked, "Ambiguous"):
            self.human("source", "d-offer", "evidence_matches", reply="looks good")
        self.human("source", "d-offer", "pending", reply="looks good")
        self.assertFalse(rt.source_passed(self.run, rt.load(self.run), "d-offer"))
        with self.assertRaisesRegex(rt.Blocked, "Fixture human"):
            self.human("source", "d-offer", "evidence_matches", mode="real")
        m = rt.load(self.run)["manifest"]
        m["fixture"] = False
        rt.store(self.run, "manifest.json", m)
        with self.assertRaisesRegex(rt.Blocked, "Fixture human"):
            self.human("source", "d-offer", "evidence_matches")

    def test_current_offer_award_and_scoped_outcome_rules(self):
        bundle = rt.read(FIXTURES / "cases.json")
        self.assertTrue(rt.validate_bundle(bundle))
        mutations = [lambda b: b["cases"][0]["opportunities"][0].update({"status": "historical"}), lambda b: b["cases"][0]["routes"][0].update({"usable": False}), lambda b: b["cases"][1]["decisions"][0].update({"outcome": "current_opportunity"}), lambda b: b["cases"][1]["decisions"][0]["revisit"].update({"trigger": ""}), lambda b: b["cases"][1]["decisions"][0].update({"outcome": "exclude_scope"}), lambda b: b["cases"][0]["routes"][0].update({"status": "invited"})]
        for mutate in mutations:
            with self.subTest(mutate=mutate):
                changed = copy.deepcopy(bundle)
                mutate(changed)
                with self.assertRaises(rt.Blocked):
                    rt.validate_bundle(changed)

    def test_invitation_identity_and_scope_cannot_be_borrowed(self):
        b = rt.read(FIXTURES / "cases.json")
        b["need"]["applicant_id"] = "applicant-one"
        route = b["cases"][0]["routes"][0]
        claim = b["cases"][0]["claims"][0]
        route.update({"status": "invited", "invitation_claim": "c-offer"})
        claim.update({"claim_type": "applicant_invitation", "applicant": "another-applicant"})
        with self.assertRaisesRegex(rt.Blocked, "this applicant"):
            rt.validate_bundle(b)
        claim["applicant"] = "applicant-one"
        self.assertTrue(rt.validate_bundle(b))
        b["cases"][0]["decisions"][0]["scope"] = "Different mechanism"
        with self.assertRaisesRegex(rt.Blocked, "invitation scope"):
            rt.validate_bundle(b)

    def test_tracker_snapshot_change_stales_proposal_not_source_gate(self):
        self.source_passes()
        self.invoke("tracker-reviewer", self.reconciliation([self.proposal()]))
        state = rt.load(self.run)
        state["manifest"]["tracker"]["date"] = "2026-12-07"
        rt.store(self.run, "manifest.json", state["manifest"])
        self.assertTrue(rt.source_passed(self.run, rt.load(self.run), "d-offer"))
        with self.assertRaisesRegex(rt.Blocked, "stale (tracker|disposition)"):
            rt.validate_proposals(self.run, rt.load(self.run))

    def test_run_and_role_slot_symlink_escape(self):
        with self.assertRaisesRegex(rt.Blocked, "escapes"):
            rt.run_path(self.root / "elsewhere")
        active = self.root / "work/active"
        active.mkdir(parents=True)
        elsewhere = self.root / "outside"
        elsewhere.mkdir()
        (active / "prospect-finder").symlink_to(elsewhere, target_is_directory=True)
        with self.assertRaisesRegex(rt.Blocked, "escapes"):
            rt.prepare(self.run, "prospect-finder")

    def panel_receipt(self):
        state = rt.load(self.run)
        frozen = state["manifest"]["panel"]["fingerprint"]
        roles = ["member"] * 6 + ["synthesis"] + ["adversarial"] * 4 + ["final_synthesis"]
        steps = []
        for i, role in enumerate(roles):
            aid = f"panel-agent-{i}"
            report = self.run / "revisions" / f"panel-{i}.md"
            report.parent.mkdir(exist_ok=True)
            report.write_text("Synthetic whole-task report. Not a model execution.\n")
            peers = [] if role == "member" else [s["agent_id"] for s in steps[:6]] if role == "synthesis" else [s["agent_id"] for s in steps[:7]] if role == "adversarial" else [s["agent_id"] for s in steps]
            steps.append({"role": role, "agent_id": aid, "fresh": True, "mode": "fixture", "dispatch_ref": "synthetic panel", "completed_at": f"2026-12-06T00:{i:02d}:00Z", "packet_fingerprint": frozen, "received_reports": peers, "report_path": str(report.relative_to(self.run))})
        return {"fingerprint": frozen, "invocations": steps, "unresolved_material_findings": 0, "resolution": "Synthetic resolved findings", "dissent": [], "additional_open_attempts": 0}

    def test_council_complete_order_freshness_scope_and_pending_guard(self):
        self.checked()
        rt.panel(self.run, reason="user_request")
        with self.assertRaisesRegex(rt.Blocked, "council"):
            self.human("source", "d-offer", "evidence_matches")
        base = self.panel_receipt()
        mutations = [lambda x: x["invocations"].pop(), lambda x: x["invocations"][7].update({"agent_id": x["invocations"][0]["agent_id"]}), lambda x: x.update({"fingerprint": "stale"}), lambda x: x["invocations"][1].update({"received_reports": ["panel-agent-0"]})]
        for mutate in mutations:
            receipt = copy.deepcopy(base)
            mutate(receipt)
            self.write(self.root / "panel.json", receipt)
            with self.assertRaises(rt.Blocked):
                rt.panel(self.run, complete=self.root / "panel.json")
        self.write(self.root / "panel.json", base)
        rt.panel(self.run, complete=self.root / "panel.json")
        self.human("source", "d-offer", "evidence_matches")
        state = rt.load(self.run)
        self.assertTrue(rt.panel_current(state))
        state["cases"]["cases"][0]["decisions"][0]["Why Review"] = "Changed rationale"
        self.assertFalse(rt.panel_current(state))

    def test_dependency_cycle_unknown_and_format_revision(self):
        b = rt.read(FIXTURES / "cases.json")
        before = rt.fingerprint(b, "d-offer")
        b["cases"][0]["decisions"][0]["revision"] = 2
        self.assertEqual(before, rt.fingerprint(b, "d-offer"))
        b["cases"][0]["evidence"][0]["deps"] = ["d-offer"]
        with self.assertRaisesRegex(rt.Blocked, "cycle"):
            rt.validate_bundle(b)
        b["cases"][0]["evidence"][0]["deps"] = ["missing"]
        with self.assertRaisesRegex(rt.Blocked, "Missing dependency"):
            rt.validate_bundle(b)

    def test_no_model_client_cli_is_executable(self):
        completed = subprocess.run([sys.executable, str(REPO / "scripts/run_tools.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0)
        self.assertIn("prepare", completed.stdout)


if __name__ == "__main__":
    unittest.main()
