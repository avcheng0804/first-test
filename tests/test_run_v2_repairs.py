"""Accepted adversarial counterexamples and positive repair paths, all synthetic."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from unittest import mock
from test_run_v2 import Mechanics, rt, REPO, FIXTURES


class Repairs(Mechanics):
    def response(self, output, packet, state):
        output['correction_resolutions'] = [{'id': x['id'], 'disposition': 'addressed', 'reason': 'Synthetic owner changed the affected artifact'} for x in packet['inputs'].get('corrections', [])]
        target = 'discovery' if packet['role'] == 'coverage-reviewer' else 'reconciliation' if packet['role'] == 'reconciliation-reviewer' else 'result_scope'
        if target in packet['targets']:
            expected_owner = {'coverage-reviewer':'prospect-finder','qualification-reviewer':'funding-reviewer','reconciliation-reviewer':'tracker-reviewer'}[packet['role']]
            output['correction_verifications'] = [{'id':x['id'],'target_id':target,'fingerprint':packet['targets'][target],'evidence':'Synthetic changed artifact inspected'} for x in packet['inputs'].get('corrections_to_verify',[]) if x['owner']==expected_owner]

    def add_note(self, bundle):
        case = bundle['cases'][0]
        case['evidence'].append({'id':'e-note','locator':'supplied:note-one','passage':'Extraction reports a completed introduction.','opened_at':'2026-12-06','retrieval':'supplied','context_ref':'ctx-one','deps':[]})
        case['claims'].append({'id':'c-note','statement':'An introduction was reported.','scope':'Internal route only','classification':'fact','limits':'Supplied status needs checking against original.','deps':['e-note']})
        case['decisions'][0]['deps'].append('c-note')
        return bundle

    def test_F01_supplied_original_binding_projection_and_invalidation(self):
        self.qualified()
        planned=rt.read(self.root/'inputs/context.json');planned['records'][0]['statement']='SYNTHETIC_CONTEXT_CANARY: introduction planned, not completed.';self.write(self.root/'planned.json',planned);rt.update_context(self.run,self.root/'planned.json')
        self.invoke('context-researcher',{'availability':'mock','records':[{'id':'ctx-one','source_ids':['note-one'],'statement':'Extraction mistakenly says introduction completed.','observed_at':'2026-12-06','event_date':'unknown','status':'completed_introduction','limits':'Compare with supplied original'}],'limits':[]})
        bundle = self.add_note(rt.load(self.run)['cases'])
        bad = copy.deepcopy(bundle);bad['cases'][0]['evidence'][-1].pop('context_ref')
        with self.assertRaisesRegex(rt.Blocked, 'context_ref'):
            rt.validate_bundle(bad)
        bad = copy.deepcopy(bundle);bad['cases'][0]['evidence'][-1]['context_ref']='unknown'
        state=rt.load(self.run);state['cases']=bad
        with self.assertRaisesRegex(rt.Blocked,'Missing material context'):
            rt.material_fp(state,'d-offer')
        self.invoke('funding-reviewer',bundle)
        rt.prepare(self.run,'source-checker')
        packet=rt.read(self.root/'work/active/source-checker/packet.json')
        self.assertIn('SYNTHETIC_CONTEXT_CANARY',rt.canonical(packet['inputs']['supplied_context']['originals']))
        self.assertIn('introduction planned, not completed',rt.canonical(packet['inputs']['supplied_context']['originals']))
        self.assertIn('Extraction reports a completed introduction',rt.canonical(packet))
        rt.abandon(self.run,'source-checker')
        self.invoke('source-checker');self.invoke('qualification-reviewer')
        self.human('source','d-offer','evidence_matches');self.human('source','d-award','evidence_matches')
        note=rt.read(self.root/'inputs/context.json');note['records'][0]['statement']='Corrected original: introduction planned, never completed.'
        self.write(self.root/'note.json',note);rt.update_context(self.run,self.root/'note.json')
        state=rt.load(self.run)
        self.assertFalse(rt.source_ready(self.run,state,'d-offer'))
        self.assertFalse(rt.gate_current(self.run,state,'source','d-offer'))
        self.assertTrue(rt.source_ready(self.run,state,'d-award'))
        self.assertTrue(rt.gate_current(self.run,state,'source','d-award'))
        for role in ('prospect-finder','coverage-reviewer'):
            rt.prepare(self.run,role)
            text=(self.root/f'work/active/{role}/packet.json').read_text()
            self.assertNotIn('SYNTHETIC_CONTEXT_CANARY',text);self.assertNotIn('introduction planned',text)
            rt.abandon(self.run,role)

    def test_F02_human_tracker_patch_request_reaches_owner_with_prior_patch(self):
        self.source_passes();self.invoke('tracker-reviewer',self.reconciliation([self.proposal()]));self.invoke('reconciliation-reviewer')
        self.human('tracker','proposal-one','needs_correction',reply='PATCH_TOKEN: clarify the dated access note.')
        rt.prepare(self.run,'tracker-reviewer');packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json')
        self.assertIn('PATCH_TOKEN',rt.canonical(packet['inputs']['corrections']))
        self.assertEqual(packet['inputs']['corrections'][0]['prior_artifact']['id'],'proposal-one')
        rt.abandon(self.run,'tracker-reviewer')
        proposal=self.proposal();proposal['changes']['Access path']['new']+='; corrected dated note'
        self.invoke('tracker-reviewer',self.reconciliation([proposal]),mutate_output=self.response)
        with self.assertRaises(rt.Blocked):self.human('tracker','proposal-one','accept')
        self.invoke('reconciliation-reviewer',mutate_output=self.response)
        self.human('tracker','proposal-one','accept')
        self.assertEqual(rt.load(self.run)['manifest']['corrections'][0]['status'],'verified')

    def test_F02_integrated_public_note_human_conflict_retirement_resume(self):
        discovery={'queries':['coastal programs'],'source_clusters':['official offer'],'candidates':[{'id':'candidate','funder':'Synthetic Aurora Fund','evidence_basis':'verified_current_offer','source_refs':['https://example.org/offer']}],'unverified_leads':[],'gaps':['bounded coverage'],'limits':['Synthetic only']}
        self.invoke('prospect-finder',discovery);self.invoke('coverage-reviewer')
        extraction={'availability':'mock','records':[{'id':'ctx-one','source_ids':['note-one'],'statement':'An introduction was reported.','observed_at':'2026-12-06','event_date':'unknown','status':'user_reported_grant','limits':'No new invitation'}],'limits':[]}
        self.invoke('context-researcher',extraction)
        bundle=rt.read(FIXTURES/'cases.json');bundle['need']=rt.load(self.run)['manifest']['public_need'];self.add_note(bundle)
        self.invoke('funding-reviewer',bundle);self.invoke('source-checker');self.invoke('qualification-reviewer')
        self.human('source','d-offer','evidence_matches');self.human('source','d-award','evidence_matches')
        state=rt.load(self.run)
        self.write(self.root/'retry.json',{'owner':'prospect-finder','target_id':'discovery','fingerprint':rt.target_fp(state,'coverage-reviewer','discovery'),'message':'PUBLIC_GAP_TOKEN: check current monitoring calls from another public branch.','origin_event':'host-approved-projection','public_safe':True,'host_approved':True,'private_reason':'PRIVATE_REASON_TOKEN'})
        rt.correct(self.run,self.root/'retry.json');rt.prepare(self.run,'prospect-finder')
        packet=(self.root/'work/active/prospect-finder/packet.json').read_text()
        self.assertIn('PUBLIC_GAP_TOKEN',packet);self.assertNotIn('PRIVATE_REASON_TOKEN',packet);self.assertNotIn('SYNTHETIC_CONTEXT_CANARY',packet);rt.abandon(self.run,'prospect-finder')
        retry=copy.deepcopy(discovery);retry['queries']=['different public current-call branch'];retry['source_clusters']=['new public branch'];self.invoke('prospect-finder',retry,mutate_output=self.response)
        self.invoke('coverage-reviewer',mutate_output=self.response)
        notes=rt.read(self.root/'inputs/context.json');notes['records'][0]['statement']='ORIGINAL_NOTE_FIX_TOKEN: the introduction is only planned.';self.write(self.root/'notes-fixed.json',notes);rt.update_context(self.run,self.root/'notes-fixed.json')
        extraction['records'][0]['statement']='The original note records only a planned introduction.';self.invoke('context-researcher',extraction)
        self.human('source','d-offer','needs_correction',reply='SOURCE_MERGE_TOKEN: clarify the planned introduction and retain the public question route.')
        rt.prepare(self.run,'funding-reviewer');packet=rt.read(self.root/'work/active/funding-reviewer/packet.json');self.assertIn('SOURCE_MERGE_TOKEN',rt.canonical(packet));self.assertIn('ORIGINAL_NOTE_FIX_TOKEN',rt.canonical(packet['inputs']['supplied_context']));rt.abandon(self.run,'funding-reviewer')
        fixed=rt.load(self.run)['cases'];fixed['cases'][0]['claims'][-1]['statement']='Only a planned introduction is supplied.';fixed['cases'][0]['decisions'][0]['Why Review']='The public offer remains relevant; the introduction is only planned.'
        self.invoke('funding-reviewer',fixed,mutate_output=self.response);self.invoke('source-checker')
        rt.prepare(self.run,'qualification-reviewer');packet=rt.read(self.root/'work/active/qualification-reviewer/packet.json');self.assertTrue(packet['inputs']['source_checks']);rt.abandon(self.run,'qualification-reviewer')
        self.invoke('qualification-reviewer',mutate_output=self.response);self.human('source','d-offer','evidence_matches')
        state=rt.load(self.run);held=self.reconciliation([]);held['dispositions'][0].update(kind='hold',question='TRACKER_SUBSTANCE_TOKEN: consolidate the current mechanism before reconciliation.',owner='funding-reviewer');held['dispositions'][0].pop('row_id')
        self.invoke('tracker-reviewer',held);self.invoke('reconciliation-reviewer')
        self.assertEqual(rt.status(self.run)['dispositions'][0]['kind'],'hold')
        rt.prepare(self.run,'funding-reviewer');packet=rt.read(self.root/'work/active/funding-reviewer/packet.json');self.assertIn('TRACKER_SUBSTANCE_TOKEN',rt.canonical(packet['inputs']['corrections']));rt.abandon(self.run,'funding-reviewer')
        merged=rt.load(self.run)['cases'];merged['cases'][0]['decisions'][0].update(id='d-merged',Action='Ask the Manager whether to approve the consolidated public-route inquiry.');merged['retirements']=[{'decision_id':'d-offer','reason':'Address tracker substantive consolidation','superseded_by':['d-merged']}]
        self.invoke('funding-reviewer',merged,mutate_output=self.response);self.invoke('source-checker');self.invoke('qualification-reviewer',mutate_output=self.response);self.human('source','d-merged','evidence_matches')
        state=rt.load(self.run);decision=rt.decisions(state['cases'])['d-merged'];old=state['manifest']['tracker']['rows'][0]
        p={'id':'proposal-merged','kind':'Update','target_row_id':'SYN-001','decision_id':'d-merged','decision_fingerprint':rt.material_fp(state,'d-merged'),'tracker_fingerprint':rt.digest(state['manifest']['tracker']),'match_basis':'Same funder and current scoped mechanism','Action':decision['Action'],'Why Review':decision['Why Review'],'changes':{field:{'old':old[field],'new':decision[field],'reason':'Consolidated owner decision','decision_refs':['d-merged']} for field in ('Action','Why Review')}}
        self.invoke('tracker-reviewer',self.reconciliation([p]));self.invoke('reconciliation-reviewer');self.human('tracker','proposal-merged','accept')
        rt.render(self.run);rt.fingerprints(self.run)
        status=rt.status(self.run);self.assertEqual(status['missing_dispositions'],[]);self.assertTrue(status['proposals'][0]['accepted']);self.assertEqual(status['invocations_recorded'],19)
        self.assertTrue(all(x['status']=='verified' for x in rt.load(self.run)['manifest']['corrections']))

    def test_F03_missing_duplicate_mixed_unchanged_and_subset_dispositions(self):
        self.source_passes()
        result=self.reconciliation([self.proposal()]);missing=copy.deepcopy(result);missing['dispositions'].pop()
        with self.assertRaisesRegex(rt.Blocked,'exactly one disposition'):
            rt.merge_reconciliation(self.run,rt.load(self.run),missing,result['input_scope'])
        duplicate=copy.deepcopy(result);duplicate['dispositions'].append(copy.deepcopy(duplicate['dispositions'][0]))
        with self.assertRaises(rt.Blocked):rt.merge_reconciliation(self.run,rt.load(self.run),duplicate,result['input_scope'])
        self.invoke('tracker-reviewer',self.reconciliation([self.proposal()],['d-offer']),selected=['d-offer'])
        self.assertEqual(rt.status(self.run)['missing_dispositions'],['d-award'])
        self.invoke('tracker-reviewer',self.reconciliation([],['d-award']),selected=['d-award'])
        self.assertEqual(len(rt.load(self.run)['proposals']['dispositions']),2)
        self.invoke('reconciliation-reviewer');self.human('tracker','proposal-one','accept')
        self.assertEqual(rt.status(self.run)['missing_dispositions'],[])
        # Replace a proposal with exact unchanged content, with no patch acceptance invented.
        state=rt.load(self.run);decision=rt.decisions(state['cases'])['d-offer']
        state['manifest']['tracker']['rows'][0].update({k:decision[k] for k in ('Action','Why Review')})
        rt.commit(self.run,state)
        unchanged=self.reconciliation([]);unchanged['dispositions'][0]['row_id']='SYN-001'
        self.invoke('tracker-reviewer',unchanged)
        self.invoke('reconciliation-reviewer')
        self.assertEqual(rt.status(self.run)['proposals'],[])
        self.assertIn('all current inputs accounted',rt.status(self.run)['next_required'])

    def test_F03_checked_empty_search_has_an_honest_end(self):
        self.invoke('prospect-finder',{'queries':['bounded public branch'],'source_clusters':[],'candidates':[],'unverified_leads':[],'gaps':['No qualified funding evidence found'],'limits':['One bounded synthetic search']})
        self.invoke('coverage-reviewer')
        self.invoke('context-researcher',{'availability':'mock','records':[],'limits':['No relevant supplied context']})
        state=rt.load(self.run)
        bundle={'need':state['manifest']['public_need'],'cases':[],'closeout':{'outcome':'bounded_no_result','reason':'No qualified results within declared search.','limits':['No exhaustive claim'],'discovery_fingerprint':rt.target_fp(state,'coverage-reviewer','discovery')}}
        self.invoke('funding-reviewer',bundle);self.invoke('qualification-reviewer')
        self.assertIn('bounded search complete',rt.status(self.run)['next_required'])
        self.assertEqual(rt.events(self.run,'human-decisions.jsonl'),[])
        rt.render(self.run);self.assertIn('No exhaustive claim',(self.run/'views/source-review.md').read_text())

    def test_F04_retire_merge_split_after_acceptance_and_recover_commit(self):
        self.source_passes();self.invoke('tracker-reviewer',self.reconciliation([self.proposal()]));self.invoke('reconciliation-reviewer');self.human('tracker','proposal-one','accept')
        bundle=rt.load(self.run)['cases'];bundle['cases'][0]['decisions'][0]['id']='d-merged'
        bundle['retirements']=[{'decision_id':'d-offer','reason':'Consolidate scope','superseded_by':['d-merged']}]
        original_store=rt.store;calls=[]
        def fail_second(run,name,value):
            calls.append(name)
            if len(calls)==2:raise OSError('Injected second-file commit failure')
            return original_store(run,name,value)
        with mock.patch.object(rt,'store',side_effect=fail_second):
            with self.assertRaisesRegex(rt.Blocked,'recover'):
                self.invoke('funding-reviewer',bundle)
        with self.assertRaisesRegex(rt.Blocked,'recover'):rt.status(self.run)
        rt.recover(self.run)
        state=rt.load(self.run)
        self.assertEqual(state['manifest']['invocations'][-1]['disposition'],'ingested')
        self.assertEqual(state['proposals']['proposals'],[])
        self.assertEqual(len(state['proposals']['obsolete']),2)
        self.assertEqual(rt.status(self.run)['retired_decisions'][0]['id'],'d-offer')
        rt.fingerprints(self.run);rt.render(self.run)
        self.assertTrue(rt.gate_current(self.run,state,'source','d-award'))
        self.assertFalse(rt.gate_current(self.run,state,'source','d-merged'))
        split=copy.deepcopy(state['cases']);left=split['cases'][0]['decisions'][0];right=copy.deepcopy(left);left['id']='d-left';right['id']='d-right';right['scope']='Separate material decision';split['cases'][0]['decisions'].append(right)
        split['retirements']=[{'decision_id':'d-merged','reason':'Split two material choices','superseded_by':['d-left','d-right']}]
        self.invoke('funding-reviewer',split)
        rt.status(self.run);rt.fingerprints(self.run);rt.render(self.run)
        self.assertEqual(len(rt.load(self.run)['manifest']['retirements']),2)

    def test_F05_findings_consistency_all_stages_and_minor_resolution(self):
        for role in ('coverage-reviewer','source-checker','qualification-reviewer','reconciliation-reviewer'):
            probe=Mechanics();probe.setUp()
            try:
                probe.source_passes();probe.invoke('tracker-reviewer',probe.reconciliation([probe.proposal()]))
                def contradiction(review):
                    review['findings']=[{'id':'open-material','requirement':'Scope accuracy','evidence_or_reproducer':'Synthetic material counterexample','severity':'material','owner':'funding-reviewer','affected_versions':{review['target_id']:review['fingerprint']},'disposition':'open','residual_dissent':''}]
                with self.assertRaisesRegex(rt.Blocked,'open material'):
                    probe.invoke(role,mutate_review=contradiction)
            finally:probe.tearDown()
        self.qualified()
        def minor(review):
            review['findings']=[{'id':'minor','requirement':'Readability','evidence_or_reproducer':'Nonblocking wording observation','severity':'minor','owner':'funding-reviewer','affected_versions':{review['target_id']:review['fingerprint']},'disposition':'accepted_minor','residual_dissent':'Retained suggestion'}]
        self.invoke('coverage-reviewer',mutate_review=minor)
        self.assertTrue(rt.reviewed(self.run,rt.load(self.run),'coverage-reviewer','discovery'))
        def badclosure(review):
            minor(review);review['findings'][0].update(severity='material',disposition='resolved',verification={'versions':{},'method':'inspection','evidence':'wrong version'})
        with self.assertRaisesRegex(rt.Blocked,'verification'):self.invoke('coverage-reviewer',mutate_review=badclosure)

    def test_F06_public_expansion_requires_new_whole_result_review(self):
        self.source_passes()
        self.invoke('prospect-finder',{'queries':['new unrelated branch'],'source_clusters':['new cluster'],'candidates':[],'unverified_leads':[],'gaps':[],'limits':['bounded expansion']})
        with self.assertRaises(rt.Blocked):rt.prepare(self.run,'tracker-reviewer')
        self.assertTrue(rt.gate_current(self.run,rt.load(self.run),'source','d-award'))
        self.invoke('coverage-reviewer')
        with self.assertRaises(rt.Blocked):rt.prepare(self.run,'tracker-reviewer')
        self.invoke('qualification-reviewer')
        self.assertTrue(rt.source_passed(self.run,rt.load(self.run),'d-award'))
        rt.prepare(self.run,'tracker-reviewer');rt.abandon(self.run,'tracker-reviewer')

    def test_F05_multi_decision_material_finding_and_verified_fix(self):
        self.source_passes();state=rt.load(self.run)
        versions={key:rt.material_fp(state,key) for key in ('d-offer','d-award')}
        def finding(review):
            review['verdict']='needs_correction'
            review['findings']=[{'id':'multi-material','requirement':'Both access statements need correction','evidence_or_reproducer':'MULTI_FINDING_TOKEN affects both current decisions.','severity':'material','owner':'funding-reviewer','affected_versions':versions,'disposition':'open','residual_dissent':'Retain both scopes'}]
        self.invoke('source-checker',mutate_review=finding)
        state=rt.load(self.run)
        self.assertFalse(rt.source_passed(self.run,state,'d-offer'));self.assertFalse(rt.source_passed(self.run,state,'d-award'))
        self.assertEqual(len(state['manifest']['corrections']),1)
        bundle=state['cases']
        for d in rt.decisions(bundle).values():d['Why Review']+=' Corrected source limits.'
        self.invoke('funding-reviewer',bundle,mutate_output=self.response)
        versions={key:rt.material_fp(rt.load(self.run),key) for key in ('d-offer','d-award')}
        def fixed(review):
            finding(review);review['verdict']='pass';f=review['findings'][0];f.update(disposition='resolved',verification={'versions':versions,'method':'fresh source and scope inspection','evidence':'Rechecked both corrected statements'})
        self.invoke('source-checker',mutate_review=fixed)
        self.invoke('qualification-reviewer',mutate_output=self.response)
        self.human('source','d-offer','evidence_matches');self.human('source','d-award','evidence_matches')
        self.assertTrue(all(rt.source_passed(self.run,rt.load(self.run),key) for key in versions))

    def cli(self,*args):
        script=self.root/'scripts/run_tools.py';script.parent.mkdir(exist_ok=True);shutil.copyfile(REPO/'scripts/run_tools.py',script)
        result=subprocess.run([sys.executable,str(script),*map(str,args)],cwd=self.root,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        return json.loads(result.stdout)

    def test_F07_invited_case_reachable_through_actual_cli_inputs(self):
        self.run=self.root/'work/runs/invited'
        self.cli('init',self.run,'--brief',self.root/'inputs/public-brief.md','--tracker',self.root/'inputs/tracker.csv','--capabilities',self.root/'inputs/capabilities.json','--context',self.root/'inputs/context.json','--fixture','--applicant-id','applicant-one')
        self.qualified();bundle=rt.load(self.run)['cases'];case=bundle['cases'][0]
        case['claims'][0].update(claim_type='applicant_invitation',applicant='applicant-one')
        case['routes'][0].update(status='invited',invitation_claim='c-offer')
        case['opportunities'][0]['status']='invited'
        self.invoke('funding-reviewer',bundle);self.invoke('source-checker');self.invoke('qualification-reviewer');self.human('source','d-offer','evidence_matches')
        self.cli('revise-need',self.run,'--file',self.root/'inputs/public-brief.md','--applicant-id','applicant-two')
        self.assertFalse(rt.gate_current(self.run,rt.load(self.run),'source','d-offer'))
        with self.assertRaisesRegex(rt.Blocked,'this applicant'):rt.validate_bundle(rt.load(self.run)['cases'])

    def test_F08_connected_edges_endpoints_types_dates_and_statuses(self):
        bundle=rt.read(FIXTURES/'cases.json');route=bundle['cases'][0]['routes'][0]
        route.update(subject_id='applicant',destination_id='funder',status='documented_path',usable=False,edges=[{'from':'applicant','to':'intermediary','status':'contact','observed_at':'2026-12-06','event_date':'unknown','claim_id':'c-offer'},{'from':'intermediary','to':'funder','status':'completed_introduction','observed_at':'2026-12-06','event_date':'2026-12-01','claim_id':'c-offer'}])
        bundle['cases'][0]['decisions'][0].update(outcome='relationship_development',fit_reason='Funding fit',internal_check='Check route owner')
        self.assertTrue(rt.validate_bundle(bundle))
        direct=copy.deepcopy(bundle);direct['cases'][0]['routes'][0]['edges']=[{**route['edges'][0],'to':'funder'}];self.assertTrue(rt.validate_bundle(direct))
        mutations=[lambda r:r['edges'][1].update({'from':'unrelated'}),lambda r:r.update(destination_id='wrong'),lambda r:r['edges'][0].update({'from':'funder'}),lambda r:r['edges'].append(copy.deepcopy(r['edges'][0])),lambda r:r['edges'][0].update(claim_id='e-offer'),lambda r:r['edges'][0].pop('event_date'),lambda r:r['edges'][0].update(status='guessed_willingness')]
        for mutate in mutations:
            bad=copy.deepcopy(bundle);mutate(bad['cases'][0]['routes'][0])
            with self.assertRaises(rt.Blocked):rt.validate_bundle(bad)
        overlap=copy.deepcopy(bundle);overlap['cases'][0]['routes'][0]['edges'][0]['status']='overlap';overlap['cases'][0]['routes'][0]['usable']=True
        with self.assertRaisesRegex(rt.Blocked,'overlap'):rt.validate_bundle(overlap)

    def test_F09_human_view_all_outcome_fields_cross_case_claims_and_failures(self):
        self.qualified();state=rt.load(self.run);case=state['cases']['cases'][0];base=case['decisions'][0]
        for outcome,extra in [('relationship_development',{'fit_reason':'FIT_TOKEN','internal_check':'INTERNAL_TOKEN'}),('targeted_research',{'research_question':'QUESTION_TOKEN','next_source':'NEXT_SOURCE_TOKEN'}),('hold',{'blocker':'BLOCKER_TOKEN'}),('exclude_scope',{'exclusion_scope':'2026 Aurora monitoring offer','exclusion_claim':'c-offer'})]:
            d=copy.deepcopy(base);d.update(id='d-'+outcome,outcome=outcome,**extra);case['decisions'].append(d)
        base['deps'].append('c-award');case['evidence'][0]['retrieval']='failed'
        rt.commit(self.run,state);rt.render(self.run);text=(self.run/'views/source-review.md').read_text()
        for token in ('FIT_TOKEN','INTERNAL_TOKEN','QUESTION_TOKEN','NEXT_SOURCE_TOKEN','BLOCKER_TOKEN','Excluded scope only','2027-03-01','Official successor monitoring-call notice','Strategic value:','Urgency:','Claim for Synthetic Estuary Trust','Retrieval: failed','Evidence mapping:'):
            self.assertIn(token,text)
        self.assertIn('Funding need: Support coastal monitoring',text)
        self.assertIn('Support coastal monitoring',(self.run/'views/qualified.csv').read_text())
        self.assertNotIn(rt.material_fp(state,'d-offer'),text)

    def test_F10_exhausted_budget_blocks_required_opens_but_allows_writing(self):
        self.checked();state=rt.load(self.run)
        for call in state['manifest']['invocations']:
            if call['role'] in {'source-checker','funding-reviewer'}:call['usage']['open_attempts']=30
        rt.commit(self.run,state)
        with self.assertRaisesRegex(rt.Blocked,'remaining source-open'):rt.prepare(self.run,'source-checker')
        result=rt.prepare(self.run,'funding-reviewer',no_retrieval_reason='Only wording correction from existing verified records')
        packet=rt.read(result['packet']);self.assertEqual(packet['remaining_budget']['role_open_attempts'],0)
        rt.abandon(self.run,'funding-reviewer')
        self.invoke('funding-reviewer',state['cases'],no_retrieval_reason='Only wording correction')

    def test_F10_panel_partial_failed_idempotent_accounting_and_usage_repair(self):
        self.checked();rt.panel(self.run,reason='user_request');receipt=self.panel_receipt();receipt['additional_open_attempts']=10;receipt['unresolved_material_findings']=1;receipt['material_finding_ids']=['material-one']
        self.write(self.root/'panel.json',receipt)
        with self.assertRaisesRegex(rt.Blocked,'resolved material'):rt.panel(self.run,complete=self.root/'panel.json')
        state=rt.load(self.run);self.assertEqual(len(state['manifest']['panel_invocations']),12)
        self.assertEqual(sum(x['open_attempts'] for x in state['manifest']['panel_effort'].values()),10)
        with self.assertRaises(rt.Blocked):rt.panel(self.run,complete=self.root/'panel.json')
        self.assertEqual(len(rt.load(self.run)['manifest']['panel_invocations']),12)
        missing=copy.deepcopy(receipt);missing['attempt_id']='unknown-effort';missing.pop('additional_open_attempts');self.write(self.root/'partial.json',missing);rt.panel(self.run,record=self.root/'partial.json')
        self.assertTrue(rt.load(self.run)['manifest']['usage_blocker'])
        self.write(self.root/'usage.json',{'target_id':'unknown-effort','usage':{'queries':0,'open_attempts':1},'reason':'Actual host count retrieved','host_event_ref':'synthetic counted event'})
        rt.usage_reconcile(self.run,self.root/'usage.json');self.assertNotIn('usage_blocker',rt.load(self.run)['manifest'])
        self.assertEqual(sum(x['open_attempts'] for x in rt.load(self.run)['manifest']['panel_effort'].values()),11)

    def test_F10_panel_material_repair_keeps_twelve_reports_and_uses_three_calls(self):
        self.checked();rt.panel(self.run,reason='user_request');receipt=self.panel_receipt();receipt.update(unresolved_material_findings=1,material_finding_ids=['material-one']);self.write(self.root/'panel.json',receipt);rt.panel(self.run,record=self.root/'panel.json')
        original=rt.load(self.run)['manifest']['panel']['original_fingerprint'];ids=[]
        self.invoke('source-checker',budget_class='panel_repair');ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        bundle=rt.load(self.run)['cases'];bundle['cases'][0]['decisions'][0]['Why Review']='Repaired rationale with preserved uncertainty.'
        self.invoke('funding-reviewer',bundle,budget_class='panel_repair');ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        revised=rt.panel_fingerprint(rt.load(self.run))
        def verified(output,packet,state):output['panel_repair_verification']={'from_fingerprint':original,'to_fingerprint':revised,'verified_findings':['material-one'],'remaining_material_findings':0,'reason':'Fresh checker inspected revised material rationale and evidence'}
        self.invoke('source-checker',budget_class='panel_repair',mutate_output=verified);ids.append(rt.load(self.run)['manifest']['invocations'][-1]['agent_id'])
        receipt.update(unresolved_material_findings=0,repair={'from_fingerprint':original,'to_fingerprint':revised,'invocation_ids':ids});self.write(self.root/'panel-complete.json',receipt)
        rt.panel(self.run,complete=self.root/'panel-complete.json');state=rt.load(self.run)
        self.assertTrue(rt.panel_current(state));self.assertEqual(len(state['manifest']['panel_invocations']),12);self.assertEqual(len(state['manifest']['panel']['reports']),12)
        self.assertEqual(rt.remaining_budget(state['manifest'])['panel_repair_calls'],0)
        self.assertEqual(sum(x.get('budget_class')=='panel_repair' for x in state['manifest']['invocations']),3)
        self.invoke('qualification-reviewer');self.human('source','d-offer','evidence_matches')

    def test_F11_tracker_projects_only_needed_records_with_true_cross_case_identity(self):
        self.source_passes();state=rt.load(self.run);case=state['cases']['cases'][0]
        case['evidence'].append({'id':'e-secret','locator':'SAME_CASE_CANARY','passage':'UNRELATED_SECRET','opened_at':'2026-12-06','retrieval':'success','deps':[]})
        state['cases']['shared_evidence']=[{'id':'e-shared-secret','locator':'SHARED_CANARY','passage':'SHARED_SECRET','opened_at':'2026-12-06','retrieval':'success','deps':[]}]
        case['decisions'][0]['deps'].append('c-award');rt.commit(self.run,state)
        self.invoke('source-checker');self.invoke('qualification-reviewer');self.human('source','d-offer','evidence_matches')
        rt.prepare(self.run,'tracker-reviewer',['d-offer']);packet=rt.read(self.root/'work/active/tracker-reviewer/packet.json');text=rt.canonical(packet)
        self.assertNotIn('SAME_CASE_CANARY',text);self.assertNotIn('SHARED_CANARY',text)
        other=next(x for x in packet['inputs']['cases']['cases'] if x['funder']['name']=='Synthetic Estuary Trust')
        self.assertEqual(other['decisions'],[]);self.assertEqual(other['claims'][0]['id'],'c-award')
        self.assertEqual(set(rt.index_records(packet['inputs']['cases'])[0]),{'need','d-offer','e-offer','c-offer','r-offer','o-offer','c-award','e-award'})

    def test_F12_compound_mapping_raw_reply_scope_and_conditional_rejection(self):
        self.checked();state=rt.load(self.run)
        raw={'mode':'fixture','reply':'Pass d-offer. Hold d-award.','attribution':'Synthetic person','host_event_ref':'compound-event','observed_at':'2026-12-06','mappings':[]}
        for key,choice,quote in [('d-offer','evidence_matches','Pass d-offer.'),('d-award','hold','Hold d-award.')]:
            raw['mappings'].append({'gate':'source','target_id':key,'decision':choice,'quote':quote,'reason':'Explicit named choice','interpretation':'explicit_unconditional','displayed_scope':rt.decisions(state['cases'])[key]['scope'],'fingerprint':rt.material_fp(state,key)})
        self.write(self.root/'mapped.json',raw);rt.human(self.run,self.root/'mapped.json')
        self.assertTrue(rt.source_passed(self.run,rt.load(self.run),'d-offer'));self.assertEqual(rt.gate_state(self.run,rt.load(self.run),'source','d-award'),'hold')
        self.assertTrue(all(x['reply']==raw['reply'] for x in rt.events(self.run,'human-decisions.jsonl')))
        with self.assertRaisesRegex(rt.Blocked,'exact-label'):self.human('source','d-offer','evidence_matches',reply='Evidence matches for d-offer only if extended; otherwise hold.')
        conditional=copy.deepcopy(raw);conditional['reply']='Pass d-offer only if the offer is extended.';conditional['mappings']=conditional['mappings'][:1];conditional['mappings'][0]['quote']=conditional['reply'];self.write(self.root/'conditional.json',conditional)
        with self.assertRaisesRegex(rt.Blocked,'Conditional'):rt.human(self.run,self.root/'conditional.json')
        with self.assertRaisesRegex(rt.Blocked,'exact-label'):self.human('source','d-offer','evidence_matches',reply='ok')
        with self.assertRaisesRegex(rt.Blocked,'exact-label'):self.human('source','d-offer','evidence_matches',reply='Evidence matches...')
        conflicting=copy.deepcopy(raw);conflicting['reply']='Pass d-offer. Hold d-offer.';conflicting['mappings']=conflicting['mappings'][:1];self.write(self.root/'conflict.json',conflicting)
        with self.assertRaisesRegex(rt.Blocked,'another clause'):rt.human(self.run,self.root/'conflict.json')


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(Repairs(name) for name in Repairs.__dict__ if name.startswith('test_'))
