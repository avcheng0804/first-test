from pathlib import Path
import json, copy, sys
sys.path.insert(0, str(Path(__file__).parent / 'tests'))
from test_run_v2 import Mechanics, rt, FIXTURES
out={}
def scenario(name, fn):
 t=Mechanics();t.setUp()
 try: out[name]=fn(t)
 except Exception as e: out[name]={'unexpected_error':type(e).__name__+': '+str(e)}
 finally:t.tearDown()
def packet(t,role):
 rt.prepare(t.run,role)
 return rt.read(t.root/'work/active'/role/'packet.json')
def missing(t):
 t.source_passes();t.invoke('tracker-reviewer',{'proposals':[t.proposal()],'unchanged':[]});t.invoke('reconciliation-reviewer');t.human('tracker','proposal-one','accept')
 s=rt.status(t.run)
 return {'approved_ids':[d['id'] for d in s['decisions'] if d['evidence_gate_current']], 'proposal_ids':[p['decision_id'] for p in rt.load(t.run)['proposals']['proposals']], 'unchanged':rt.load(t.run)['proposals']['unchanged'],'next_required':s['next_required']}
scenario('dropped_reconciliation_decision',missing)
def source_inputs(t):
 t.qualified()
 s=rt.load(t.run);c=s['cases']['cases'][0];c['evidence'].append({'id':'e-context','deps':[],'retrieval':'supplied','locator':'safe-note:note-one','context_ref':'ctx-one','passage':'User reports a grant','opened_at':'2026-12-06'});c['claims'].append({'id':'c-context','deps':['e-context'],'classification':'fact','scope':'Existing grant','statement':'The user reports an existing grant','limits':'No new invitation'});c['decisions'][0]['deps'].append('c-context')
 rt.store(t.run,'cases.json',s['cases'])
 p=packet(t,'source-checker')
 return {'context_in_packet':p['inputs']['context'], 'original_note_present':'SYNTHETIC_CONTEXT_CANARY' in json.dumps(p), 'source_note_reference_present':'note-one' in json.dumps(p)}
scenario('original_context_not_in_checker_packet',source_inputs)
def human_fix(t):
 t.checked();t.human('source','d-offer','needs_correction',reply='CORRECTION_CANARY: The deadline is 30 January, not 31 January.')
 p=packet(t,'funding-reviewer')
 return {'exact_reply_in_packet':'CORRECTION_CANARY' in json.dumps(p),'correction_findings':p['inputs']['correction_findings']}
scenario('human_source_correction_lost',human_fix)
def human_tracker_fix(t):
 t.source_passes();t.invoke('tracker-reviewer',{'proposals':[t.proposal()],'unchanged':[]});t.invoke('reconciliation-reviewer');t.human('tracker','proposal-one','needs_correction',reply='PATCH_CANARY: Use the alias in the row title.')
 p=packet(t,'tracker-reviewer')
 return {'exact_reply_in_packet':'PATCH_CANARY' in json.dumps(p),'previous_proposal_in_packet':'proposal-one' in json.dumps(p),'correction_findings':p['inputs']['correction_findings']}
scenario('human_tracker_correction_lost',human_tracker_fix)
def recovery(t):
 t.qualified();t.invoke('source-checker')
 def mutate(r):
  r.update(verdict='needs_correction', findings=[{'requirement':'Public coverage', 'evidence_or_reproducer':'RECOVERY_CANARY: Search current equipment offers in addition to papers.', 'severity':'material','owner':'prospect-finder'}])
 t.invoke('qualification-reviewer',mutate_review=mutate)
 p=packet(t,'prospect-finder')
 return {'qualified_gap_in_finder_packet':'RECOVERY_CANARY' in json.dumps(p),'correction_findings':p['inputs']['correction_findings']}
scenario('qualification_recovery_gap_lost',recovery)
def material_pass(t):
 t.qualified();t.invoke('source-checker')
 def mutate(r):r['findings']=[{'requirement':'Exact scope','severity':'material','owner':'funding-reviewer','evidence_or_reproducer':'The current call does not fund the requested cost','disposition':'unresolved'}]
 t.invoke('qualification-reviewer',mutate_review=mutate)
 t.human('source','d-offer','evidence_matches')
 return {'passed_with_material_unresolved_finding':rt.source_passed(t.run,rt.load(t.run),'d-offer')}
scenario('pass_with_unresolved_material_finding',material_pass)
def retire(t):
 t.source_passes();t.invoke('tracker-reviewer',{'proposals':[t.proposal()],'unchanged':[]});t.invoke('reconciliation-reviewer');t.human('tracker','proposal-one','accept')
 b=rt.load(t.run)['cases'];b['cases']=b['cases'][1:]
 try:t.invoke('funding-reviewer',b);error=None
 except Exception as e:error=type(e).__name__+': '+str(e)
 s=rt.load(t.run)
 try:status=rt.status(t.run)
 except Exception as e:status=type(e).__name__+': '+str(e)
 return {'ingest_error':error,'decision_remaining':list(rt.decisions(s['cases'])),'last_invocation':s['manifest']['invocations'][-1]['disposition'],'status':status,'slot_exists':(t.root/'work/active/funding-reviewer/packet.json').exists()}
scenario('retire_decision_breaks_resume',retire)
def edges(t):
 b=rt.read(FIXTURES/'cases.json');r=b['cases'][0]['routes'][0]
 r['edges']=[{'from':'applicant','to':'intermediary-A','claim_id':'c-offer','observed_at':'2026-12-06','status':'overlap'},{'from':'intermediary-B','to':'funder','claim_id':'c-offer','observed_at':'2026-12-06','status':'overlap'}]
 return {'disconnected_two_edge_route_accepted':rt.validate_bundle(b),'event_dates_absent':True}
scenario('relationship_route_topology',edges)
def claims_view(t):
 t.qualified();s=rt.load(t.run);a,b=s['cases']['cases'];a['decisions'][0]['deps'].append('c-award');rt.store(t.run,'cases.json',s['cases']);rt.render(t.run)
 v=(t.run/'views/source-review.md').read_text().split('## Synthetic Estuary Trust')[0]
 return {'cross_case_claim_in_source_review':'The funder made a restricted monitoring project grant' in v,'cross_case_source_url_present':'https://example.org/estuary/award' in v}
scenario('cross_case_claim_hidden_in_human_view',claims_view)
def supplied_unbound(t):
 t.qualified();s=rt.load(t.run);c=s['cases']['cases'][0];c['evidence'].append({'id':'e-context','deps':[],'retrieval':'supplied','locator':'safe-note:note-one','passage':'User reports a grant','opened_at':'2026-12-06'});c['claims'].append({'id':'c-context','deps':['e-context'],'classification':'fact','scope':'Existing grant','statement':'The user reports an existing grant','limits':'No new invitation'});c['decisions'][0]['deps'].append('c-context')
 rt.store(t.run,'cases.json',s['cases']);t.invoke('source-checker');t.invoke('qualification-reviewer');t.human('source','d-offer','evidence_matches')
 s=rt.load(t.run);before=rt.material_fp(s,'d-offer');s['manifest']['context_input']['records'][0]['statement']='CORRECTION: user confirms there is no existing grant';rt.store(t.run,'manifest.json',s['manifest']);s=rt.load(t.run)
 return {'supplied_without_context_ref_accepted':rt.validate_bundle(s['cases']),'fingerprint_unchanged':before==rt.material_fp(s,'d-offer'),'source_gate_still_passed_after_note_correction':rt.source_passed(t.run,s,'d-offer')}
scenario('supplied_evidence_unbound',supplied_unbound)
def invited(t):
 t.qualified();b=rt.load(t.run)['cases'];r=b['cases'][0]['routes'][0];c=b['cases'][0]['claims'][0]
 r.update(status='invited',invitation_claim='c-offer');c.update(claim_type='applicant_invitation',applicant='applicant-one')
 try:t.invoke('funding-reviewer',b);first='accepted'
 except Exception as e:first=type(e).__name__+': '+str(e)
 rt.abandon(t.run,'funding-reviewer');b['need']['applicant_id']='applicant-one'
 try:t.invoke('funding-reviewer',b);second='accepted'
 except Exception as e:second=type(e).__name__+': '+str(e)
 return {'without_need_applicant_id':first,'adding_applicant_id_in_owner_output':second}
scenario('invited_route_unreachable_from_initialized_need',invited)
def rejected_panel_budget(t):
 t.checked();rt.panel(t.run,reason='user_request');r=t.panel_receipt();r['unresolved_material_findings']=1;r['additional_open_attempts']=10;t.write(t.root/'panel.json',r)
 try:rt.panel(t.run,complete=t.root/'panel.json');error=None
 except Exception as e:error=type(e).__name__+': '+str(e)
 m=rt.load(t.run)['manifest']
 return {'completion_rejected':error,'submitted_invocations':len(r['invocations']),'recorded_panel_invocations':len(m.get('panel_invocations',[])),'reported_opens':r['additional_open_attempts'],'recorded_panel_opens':m.get('panel_open_attempts',0)}
scenario('rejected_panel_costs_disappear',rejected_panel_budget)
print(json.dumps(out,indent=2))
