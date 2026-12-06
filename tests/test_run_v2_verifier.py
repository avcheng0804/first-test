"""Regressions for V01-V06 from the independent repaired-build verifier."""
import copy
import unittest
from test_run_v2_repairs import Repairs, rt


def issue(review, owner='tracker-reviewer', target=None, fingerprint=None, token='RECON_FIX_TOKEN'):
    review['verdict']='needs_correction'
    review['findings']=[{'id':'recon-issue','requirement':'Matching must be correct','evidence_or_reproducer':token,'severity':'material','owner':owner,'affected_versions':{target or review['target_id']:fingerprint or review['fingerprint']},'disposition':'open','residual_dissent':''}]


class VerifierRegressions(Repairs):
    def test_V01_aggregate_clerical_finding_returns_to_tracker_without_source_reapproval(self):
        self.source_passes();self.invoke('tracker-reviewer',self.reconciliation([self.proposal()]))
        self.invoke('reconciliation-reviewer',mutate_review=issue)
        state=rt.load(self.run)
        self.assertTrue(all(rt.source_passed(self.run,state,key) for key in ('d-offer','d-award')))
        rt.prepare(self.run,'tracker-reviewer');packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json')
        self.assertIn('RECON_FIX_TOKEN',rt.canonical(packet['inputs']['corrections']))
        prior=packet['inputs']['corrections'][0]['prior_artifact']
        self.assertEqual(prior['proposals'][0]['id'],'proposal-one');self.assertEqual(len(prior['dispositions']),2)
        rt.abandon(self.run,'tracker-reviewer')
        rt.prepare(self.run,'tracker-reviewer',['d-offer','d-award']);rt.abandon(self.run,'tracker-reviewer')
        proposal=self.proposal();proposal['match_basis']='Corrected matching after RECON_FIX_TOKEN'
        self.invoke('tracker-reviewer',self.reconciliation([proposal]),mutate_output=self.response)
        with self.assertRaises(rt.Blocked):self.human('tracker','proposal-one','accept')
        rt.prepare(self.run,'reconciliation-reviewer');packet=rt.read(self.root/'work/active/reconciliation-reviewer/packet.json')
        self.assertEqual(packet['inputs']['corrections_to_verify'][0]['target_id'],'reconciliation');rt.abandon(self.run,'reconciliation-reviewer')
        self.invoke('reconciliation-reviewer',mutate_output=self.response);self.human('tracker','proposal-one','accept')
        state=rt.load(self.run)
        self.assertTrue(rt.status(self.run)['proposals'][0]['accepted'])
        self.assertEqual(len([e for e in rt.events(self.run,'human-decisions.jsonl') if e['gate']=='source']),2)
        self.assertEqual(state['manifest']['corrections'][0]['status'],'verified')

    def test_V02_issued_material_severity_and_all_targets_survive_lifecycle_updates(self):
        # Declare one extra correction attempt before any research; a rejected observed
        # downgrade consumes an invocation and must not make a later verified fix free.
        state=rt.load(self.run);state['manifest']['policy']['correction_cycles']=3;rt.commit(self.run,state)
        self.source_passes();state=rt.load(self.run)
        versions={key:rt.material_fp(state,key) for key in ('d-offer','d-award')}
        def material(review):
            if review['target_id']=='c-offer':
                issue(review,owner='funding-reviewer',token='MULTI_UNRESOLVED_TOKEN')
                review['findings'][0]['affected_versions']=versions
        self.invoke('source-checker',mutate_review=material)
        self.assertTrue(all(not rt.source_passed(self.run,rt.load(self.run),key) for key in versions))
        self.assertEqual(set(rt.load(self.run)['manifest']['corrections'][0]['affected_versions']),set(versions))
        def downgrade(review):
            material(review)
            if review['target_id']=='c-offer':
                review['verdict']='pass';review['findings'][0].update(severity='minor',disposition='accepted_minor')
        with self.assertRaisesRegex(rt.Blocked,'cannot be downgraded'):self.invoke('source-checker',mutate_review=downgrade)
        self.assertTrue(all(not rt.source_passed(self.run,rt.load(self.run),key) for key in versions))
        state=rt.load(self.run);f=copy.deepcopy(state['manifest']['corrections'][0]['finding'])
        f.update(disposition='resolved',affected_versions={'d-offer':versions['d-offer']},verification={'versions':{'d-offer':versions['d-offer']},'method':'inspection','evidence':'omits second target'})
        with self.assertRaisesRegex(rt.Blocked,'dropped an affected target'):
            rt.validate_findings(state,{'verdict':'pass','findings':[f]},rt.events(self.run,'reviews.jsonl'))
        rt.abandon(self.run,'source-checker')
        bundle=state['cases']
        for decision in rt.decisions(bundle).values():decision['Why Review']+=' Corrected material matching limits.'
        self.invoke('funding-reviewer',bundle,mutate_output=self.response)
        versions={key:rt.material_fp(rt.load(self.run),key) for key in versions}
        def fixed(review):
            material(review)
            if review['target_id']=='c-offer':
                review['verdict']='pass';review['findings'][0].update(disposition='resolved',verification={'versions':versions,'method':'fresh inspection of both affected targets','evidence':'Corrected both matching records'})
        self.invoke('source-checker',mutate_review=fixed);self.invoke('qualification-reviewer',mutate_output=self.response)
        self.human('source','d-offer','evidence_matches');self.human('source','d-award','evidence_matches')
        self.assertTrue(all(rt.source_passed(self.run,rt.load(self.run),key) for key in versions))

    def test_V03_actual_fresh_source_failure_is_distinct_from_owner_success(self):
        self.qualified()
        def failed(review):
            review['verdict']='hold'
            for check in review['checked_sources']:
                check.update(retrieval='failed',observation='FRESH_SOURCE_FAILED_TOKEN: official server refused access')
        self.invoke('source-checker',mutate_review=failed,mutate_output=lambda output,packet,state:output.update(limits=['FRESH_CHECK_LIMIT_TOKEN: current claim not independently verified']))
        rt.render(self.run);view=(self.run/'views/source-review.md').read_text()
        self.assertIn('Owner evidence record. Retrieval: success',view)
        self.assertIn('Independent retrieval: failed',view)
        self.assertIn('FRESH_SOURCE_FAILED_TOKEN',view);self.assertIn('FRESH_CHECK_LIMIT_TOKEN',view)
        self.assertIn('Fresh Source Checker review for current claim version',view)
        self.assertFalse(rt.source_ready(self.run,rt.load(self.run),'d-offer'))

    def test_V03_canonical_opportunity_and_award_fields_are_visible(self):
        self.qualified();bundle=rt.load(self.run)['cases']
        bundle['cases'][0]['opportunities'][0].update(terms='CANONICAL_TERMS_TOKEN: award capped at 1000; equipment only',application_dates='CANONICAL_DATES_TOKEN: closes 2026-12-20')
        bundle['cases'][1]['funding_examples'][0].update(amount='CANONICAL_AWARD_TOKEN: 2500',project_dates='2021-2022 historical project')
        self.invoke('funding-reviewer',bundle);rt.render(self.run);view=(self.run/'views/source-review.md').read_text()
        self.assertIn('CANONICAL_TERMS_TOKEN',view);self.assertIn('CANONICAL_DATES_TOKEN',view);self.assertIn('CANONICAL_AWARD_TOKEN',view)
        self.assertIn('2021-2022 historical project',view)

    def test_V04_unselected_finding_and_correction_envelopes_do_not_leak(self):
        self.source_passes();self.invoke('tracker-reviewer',self.reconciliation([self.proposal()]))
        fp=rt.material_fp(rt.load(self.run),'d-award')
        self.invoke('reconciliation-reviewer',mutate_review=lambda review:issue(review,target='d-award',fingerprint=fp,token='UNSELECTED_PRIVATE_CONTEXT_TOKEN planned introduction to unrelated funder'))
        rt.prepare(self.run,'tracker-reviewer',['d-offer']);packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json')
        self.assertNotIn('UNSELECTED_PRIVATE_CONTEXT_TOKEN',rt.canonical(packet))
        self.assertEqual(packet['inputs']['correction_findings'],[]);self.assertEqual(packet['inputs']['corrections'],[])
        self.assertIn('UNSELECTED_PRIVATE_CONTEXT_TOKEN',rt.canonical(rt.events(self.run,'reviews.jsonl')))
        rt.abandon(self.run,'tracker-reviewer')
        rt.prepare(self.run,'tracker-reviewer',['d-award']);packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json')
        self.assertIn('UNSELECTED_PRIVATE_CONTEXT_TOKEN',rt.canonical(packet['inputs']['correction_findings']))

    def test_V04_only_selected_quote_enters_packet_full_raw_reply_stays_in_audit(self):
        self.checked();state=rt.load(self.run)
        raw={'mode':'fixture','reply':'Pass d-offer. Hold d-award because UNSELECTED_REPLY_CONTEXT_TOKEN describes a private route.','attribution':'Synthetic person','host_event_ref':'compound-probe','observed_at':'2026-12-06','mappings':[{'gate':'source','target_id':'d-offer','decision':'evidence_matches','quote':'Pass d-offer.','reason':'Explicit named choice','interpretation':'explicit_unconditional','displayed_scope':'Current d-offer','fingerprint':rt.material_fp(state,'d-offer')}]}
        self.write(self.root/'compound.json',raw);rt.human(self.run,self.root/'compound.json');rt.prepare(self.run,'tracker-reviewer',['d-offer'])
        packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json')
        self.assertNotIn('UNSELECTED_REPLY_CONTEXT_TOKEN',rt.canonical(packet))
        self.assertEqual(packet['inputs']['source_approvals'][0]['reply'],'Pass d-offer.')
        self.assertEqual(packet['inputs']['source_approvals'][0]['raw_reply_audit_ref'],'compound-probe')
        self.assertEqual(rt.events(self.run,'human-decisions.jsonl')[-1]['reply'],raw['reply'])

    def test_V05_all_three_panel_repair_packets_contain_the_actual_original_issue(self):
        self.checked();rt.panel(self.run,reason='user_request');receipt=self.panel_receipt()
        receipt.update(unresolved_material_findings=1,material_finding_ids=['finding-one'])
        text='MATERIAL_PANEL_TOKEN: The rationale incorrectly treats the offer as paying operating costs. Correct the material rationale and verify costs for d-offer.'
        (self.run/receipt['invocations'][-1]['report_path']).write_text(text)
        self.write(self.root/'panel.json',receipt);rt.panel(self.run,record=self.root/'panel.json')
        original=rt.load(self.run)['manifest']['panel']['original_fingerprint'];seen=[];ids=[]
        def inspect(output,packet,state):
            reports=packet['inputs']['panel_repair']['original_reports']
            self.assertEqual(len(reports),12);self.assertIn('MATERIAL_PANEL_TOKEN',rt.canonical(reports))
            self.assertEqual(set(packet['inputs']['panel_repair']['affected_decision_scope']),{'d-offer','d-award'})
            seen.append(packet['role'])
        self.invoke('source-checker',budget_class='panel_repair',mutate_output=inspect);ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        bundle=rt.load(self.run)['cases'];bundle['cases'][0]['decisions'][0]['Why Review']='The offer supports monitoring costs; operating-cost support remains unverified.'
        self.invoke('funding-reviewer',bundle,budget_class='panel_repair',mutate_output=inspect);ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        revised=rt.panel_fingerprint(rt.load(self.run))
        def verify(output,packet,state):
            inspect(output,packet,state)
            output['panel_repair_verification']={'from_fingerprint':original,'to_fingerprint':revised,'verified_findings':['finding-one'],'remaining_material_findings':0,'reason':'Compared revised cost rationale with the original MATERIAL_PANEL_TOKEN issue and current sources'}
        self.invoke('source-checker',budget_class='panel_repair',mutate_output=verify);ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        receipt.update(unresolved_material_findings=0,repair={'from_fingerprint':original,'to_fingerprint':revised,'invocation_ids':ids})
        self.write(self.root/'panel-complete.json',receipt);rt.panel(self.run,complete=self.root/'panel-complete.json')
        self.assertEqual(seen,['source-checker','funding-reviewer','source-checker']);self.assertTrue(rt.panel_current(rt.load(self.run)))
        self.assertEqual(rt.load(self.run)['manifest']['panel']['reports'][receipt['invocations'][-1]['agent_id']]['text'],text)
        self.assertEqual(rt.remaining_budget(rt.load(self.run)['manifest'])['panel_repair_calls'],0)

    def test_V06_reviewed_hold_ending_does_not_hide_pending_or_missing_work_and_resumes(self):
        self.checked();self.human('source','d-offer','evidence_matches')
        held=self.reconciliation([],['d-offer']);held['dispositions'][0].update(kind='hold',question='HOLD_TOKEN: Resolve identity of this record',owner='funding-reviewer');held['dispositions'][0].pop('row_id')
        self.invoke('tracker-reviewer',held,selected=['d-offer']);self.invoke('reconciliation-reviewer')
        pending=rt.status(self.run)
        self.assertEqual(len(pending['reviewed_holds']),1);self.assertNotIn('reviewed held ending',pending['next_required'])
        self.assertIn('pending decisions',pending['next_required'])
        self.human('source','d-award','evidence_matches')
        missing=rt.status(self.run);self.assertEqual(missing['missing_dispositions'],['d-award']);self.assertNotIn('reviewed held ending',missing['next_required'])
        self.invoke('tracker-reviewer',self.reconciliation([],['d-award']),selected=['d-award']);self.invoke('reconciliation-reviewer')
        status=rt.status(self.run)
        self.assertIn('reviewed held ending',status['next_required']);self.assertIn('HOLD_TOKEN',status['next_required']);self.assertIn('funding-reviewer',status['next_required'])
        self.assertIn('funding-reviewer',status['reviewed_holds'][0]['resume']);self.assertEqual(status['proposals'],[])
        bundle=rt.load(self.run)['cases'];bundle['cases'][0]['decisions'][0]['Why Review']='Identity conflict resolved by owner evidence; reviewed scope preserved.'
        self.invoke('funding-reviewer',bundle,mutate_output=self.response);self.invoke('qualification-reviewer',mutate_output=self.response);self.human('source','d-offer','evidence_matches')
        self.invoke('tracker-reviewer',self.reconciliation([self.proposal()]));self.invoke('reconciliation-reviewer');self.human('tracker','proposal-one','accept')
        self.assertEqual(rt.status(self.run)['reviewed_holds'],[]);self.assertTrue(rt.status(self.run)['proposals'][0]['accepted'])


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(VerifierRegressions(name) for name in VerifierRegressions.__dict__ if name.startswith('test_'))
