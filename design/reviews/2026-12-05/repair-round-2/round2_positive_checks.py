import copy,json,shutil,sys,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2_repairs import Repairs,rt
HERE=Path(__file__).parent
results={}
def run(name,fn):
 h=Repairs();h.setUp()
 try:results[name]=fn(h)
 except Exception as e:results[name]={'unexpected_error':repr(e),'traceback':traceback.format_exc()}
 finally:
  shutil.copytree(h.run,HERE/'positive-artifacts'/name,dirs_exist_ok=True)
  h.tearDown()

def panel(h):
 h.checked();rt.panel(h.run,reason='user_request');receipt=h.panel_receipt();receipt.update(unresolved_material_findings=1,material_finding_ids=['independent-material-costs'])
 text='INDEPENDENT_PANEL_BODY: For d-offer the statement treats restricted monitoring support as general operating support. Requirement: preserve the funding-cost scope. Evidence: compare current terms. Repair and verify the rationale.'
 (h.run/receipt['invocations'][-1]['report_path']).write_text(text);h.write(h.root/'panel.json',receipt);rt.panel(h.run,record=h.root/'panel.json')
 original=rt.panel_fingerprint(rt.load(h.run));report_before=copy.deepcopy(rt.load(h.run)['manifest']['panel']['reports']);inspections=[];ids=[]
 def inspect(output,packet,state):
  section=packet['inputs']['panel_repair'];assert len(section['original_reports'])==12
  assert any(r['text']==text for r in section['original_reports']);assert set(section['affected_decision_scope'])=={'d-offer','d-award'}
  inspections.append({'role':packet['role'],'body_present':True,'reports':len(section['original_reports']),'from':section['from_fingerprint'],'current':section['current_fingerprint']})
 h.invoke('source-checker',budget_class='panel_repair',mutate_output=inspect);ids.append(rt.load(h.run)['manifest']['invocations'][-1]['agent_id'])
 bundle=rt.load(h.run)['cases'];bundle['cases'][0]['decisions'][0]['Why Review']='Restricted monitoring support is supported; general operating support remains unverified.'
 h.invoke('funding-reviewer',bundle,budget_class='panel_repair',mutate_output=inspect);ids.append(rt.load(h.run)['manifest']['invocations'][-1]['agent_id']);revised=rt.panel_fingerprint(rt.load(h.run));assert original!=revised
 def verify(output,packet,state):
  inspect(output,packet,state);output['panel_repair_verification']={'from_fingerprint':original,'to_fingerprint':revised,'verified_findings':['independent-material-costs'],'remaining_material_findings':0,'reason':'The revised rationale distinguishes monitoring costs from general operating support in the original issue.'}
 h.invoke('source-checker',budget_class='panel_repair',mutate_output=verify);ids.append(rt.load(h.run)['manifest']['invocations'][-1]['agent_id'])
 receipt.update(unresolved_material_findings=0,repair={'from_fingerprint':original,'to_fingerprint':revised,'invocation_ids':ids});h.write(h.root/'complete.json',receipt);rt.panel(h.run,complete=h.root/'complete.json')
 h.invoke('qualification-reviewer');h.human('source','d-offer','evidence_matches');h.human('source','d-award','evidence_matches')
 state=rt.load(h.run);assert rt.panel_current(state);assert report_before==state['manifest']['panel']['reports'];assert rt.remaining_budget(state['manifest'])['panel_repair_calls']==0
 return {'packets':inspections,'original_reports_unchanged':True,'panel_current':True,'source_passes':{d:rt.source_passed(h.run,state,d) for d in ['d-offer','d-award']},'calls':{'panel':len(state['manifest']['panel_invocations']),'panel_repair':sum(x.get('budget_class')=='panel_repair' for x in state['manifest']['invocations'])}}

def hold_resume(h):
 h.checked();h.human('source','d-offer','evidence_matches')
 held=h.reconciliation([],['d-offer']);held['dispositions'][0].update(kind='hold',question='INDEPENDENT_HOLD: resolve exact identity before proceeding',owner='funding-reviewer');held['dispositions'][0].pop('row_id')
 h.invoke('tracker-reviewer',held,selected=['d-offer']);h.invoke('reconciliation-reviewer');pending=rt.status(h.run);assert 'pending decisions' in pending['next_required']
 h.human('source','d-award','evidence_matches');missing=rt.status(h.run);assert missing['missing_dispositions']==['d-award'];assert 'held ending' not in missing['next_required']
 h.invoke('tracker-reviewer',h.reconciliation([],['d-award']),selected=['d-award']);h.invoke('reconciliation-reviewer');ending=rt.status(h.run);assert 'reviewed held ending' in ending['next_required'];assert ending['proposals']==[]
 bundle=rt.load(h.run)['cases'];bundle['cases'][0]['decisions'][0]['Why Review']='Exact funder identity confirmed within the retained funding scope.'
 h.invoke('funding-reviewer',bundle,mutate_output=h.response);h.invoke('qualification-reviewer',mutate_output=h.response);h.human('source','d-offer','evidence_matches');h.invoke('tracker-reviewer',h.reconciliation([h.proposal()]));h.invoke('reconciliation-reviewer');h.human('tracker','proposal-one','accept');rt.render(h.run)
 finished=rt.status(h.run);assert finished['reviewed_holds']==[];assert finished['proposals'][0]['accepted'];assert not finished['missing_dispositions']
 return {'pending_status':pending['next_required'],'missing_status':missing['next_required'],'held_status':ending['next_required'],'resumed_status':finished['next_required'],'accepted':True}

def all_material_targets(h):
 h.source_passes();state=rt.load(h.run);versions={d:rt.material_fp(state,d) for d in ['d-offer','d-award']}
 def issue(r):
  if r['target_id']=='c-offer':
   r['verdict']='needs_correction';r['findings']=[{'id':'independent-both','requirement':'Both rationale scopes need repair','evidence_or_reproducer':'INDEPENDENT_BOTH_TARGETS','severity':'material','owner':'funding-reviewer','affected_versions':versions,'disposition':'open','residual_dissent':''}]
 h.invoke('source-checker',mutate_review=issue);state=rt.load(h.run);assert set(state['manifest']['corrections'][0]['affected_versions'])==set(versions)
 bundle=state['cases']
 for d in rt.decisions(bundle).values():d['Why Review']+=' The corrected cost scope stays limited.'
 h.invoke('funding-reviewer',bundle,mutate_output=h.response);versions={d:rt.material_fp(rt.load(h.run),d) for d in versions}
 h.invoke('source-checker')
 error=None
 try:h.invoke('qualification-reviewer',selected=['d-offer'],mutate_output=h.response)
 except rt.Blocked as e:error=str(e)
 assert error and 'omitted an affected decision' in error
 assert all(not rt.source_passed(h.run,rt.load(h.run),d) for d in versions)
 rt.abandon(h.run,'qualification-reviewer');h.invoke('qualification-reviewer',mutate_output=h.response)
 for d in versions:h.human('source',d,'evidence_matches')
 state=rt.load(h.run);assert all(rt.source_passed(h.run,state,d) for d in versions)
 return {'partial_verification_rejected':error,'complete_verification_passed':True,'resolved_versions':state['manifest']['finding_resolutions']['independent-both']['affected_versions']}

for name,fn in [('V05_three_call_panel',panel),('V06_hold_resume_with_other_pending_work',hold_resume),('V02_all_targets_verification',all_material_targets)]:run(name,fn)
(HERE/'round2-positive-results.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
