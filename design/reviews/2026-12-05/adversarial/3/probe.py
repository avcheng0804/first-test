import sys, json, copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2 import Mechanics, rt, FIXTURES

def run(label,fn):
 h=Mechanics(); h.setUp()
 try:
  result=fn(h)
  print(json.dumps({'probe':label,'result':result},indent=2))
 finally: h.tearDown()

def omitted(h):
 h.source_passes()
 h.invoke('tracker-reviewer', {'proposals':[h.proposal()],'unchanged':[]})
 h.invoke('reconciliation-reviewer')
 h.human('tracker','proposal-one','accept')
 s=rt.status(h.run)
 return {'next_required':s['next_required'],'unreconciled_passed_decision':'d-award','decisions':s['decisions'],'proposals':s['proposals']}

def correction(h):
 h.checked()
 h.human('source','d-offer','needs_correction',reply='Needs correction: HUMAN_CORRECTION_CANARY current call excludes our applicant.')
 rt.prepare(h.run,'funding-reviewer')
 p=rt.read(h.root/'work/active/funding-reviewer/packet.json')
 return {'owner_packet_input_keys':list(p['inputs']),'correction_present':'HUMAN_CORRECTION_CANARY' in json.dumps(p),'status':rt.status(h.run)['decisions'][0]['next']}

def source_review_handoff(h):
 h.qualified()
 def annotate(r):
  for x in r['checked_sources']: x['observation']='SOURCE_CHECK_OBSERVATION_CANARY'
 h.invoke('source-checker',mutate_review=annotate)
 rt.prepare(h.run,'qualification-reviewer')
 p=rt.read(h.root/'work/active/qualification-reviewer/packet.json')
 return {'packet_input_keys':list(p['inputs']),'source_check_observation_present':'SOURCE_CHECK_OBSERVATION_CANARY' in json.dumps(p)}

def supplied(h):
 h.qualified()
 s=rt.load(h.run)
 e=s['cases']['cases'][0]['evidence'][0]
 e.update({'retrieval':'supplied','locator':'note-one','passage':'A user-reported grant supplies this claim.'})
 # No context_ref: validator should forbid supplied-fact handoff without original provenance.
 rt.validate_bundle(s['cases']); rt.store(h.run,'cases.json',s['cases'])
 h.invoke('source-checker'); h.invoke('qualification-reviewer'); h.human('source','d-offer','evidence_matches')
 before=rt.material_fp(rt.load(h.run),'d-offer')
 s=rt.load(h.run); s['manifest']['context_input']['records'][0]['statement']='CORRECTED: no grant exists.'
 rt.store(h.run,'manifest.json',s['manifest'])
 return {'unlinked_supplied_evidence_passed':True,'fingerprint_unchanged_after_note_correction':before==rt.material_fp(rt.load(h.run),'d-offer'),'source_pass_still_current':rt.source_passed(h.run,rt.load(h.run),'d-offer')}

def original_note_missing(h):
 h.qualified(); s=rt.load(h.run)
 e=s['cases']['cases'][0]['evidence'][0]; e.update({'retrieval':'supplied','locator':'note-one','context_ref':'ctx-one'})
 rt.store(h.run,'cases.json',s['cases']); rt.prepare(h.run,'source-checker')
 p=rt.read(h.root/'work/active/source-checker/packet.json')
 return {'original_supplied_note_present':'SYNTHETIC_CONTEXT_CANARY' in json.dumps(p),'context_given':p['inputs']['context']}

def invitation(h):
 h.qualified(); s=rt.load(h.run)
 b=copy.deepcopy(s['cases']); r=b['cases'][0]['routes'][0]; c=b['cases'][0]['claims'][0]
 r.update({'status':'invited','invitation_claim':c['id']}); c.update({'claim_type':'applicant_invitation','applicant':'applicant-one'})
 failures=[]
 try: rt.validate_bundle(b)
 except rt.Blocked as e: failures.append(str(e))
 b['need']['applicant_id']='applicant-one'
 try: h.invoke('funding-reviewer',b)
 except rt.Blocked as e: failures.append(str(e))
 return {'initialized_need_keys':list(s['manifest']['public_need']),'failure_without_id_then_with_id':failures}

def unresolved(h):
 h.qualified()
 def material(r):
  r['findings']=[{'requirement':'accurate support','evidence_or_reproducer':'Source contradicts the claimed applicant scope.','severity':'material','owner':'funding-reviewer','disposition':'unresolved'}]
 h.invoke('source-checker',mutate_review=material)
 h.invoke('qualification-reviewer')
 h.human('source','d-offer','evidence_matches')
 return {'unresolved_material_source_findings_accepted':True,'source_pass_current':rt.source_passed(h.run,rt.load(h.run),'d-offer')}

def recovery(h):
 h.qualified(); h.invoke('source-checker')
 def gap(r):
  r['verdict']='needs_correction'; r['findings']=[{'requirement':'coverage','evidence_or_reproducer':'PUBLIC_RETRY_CANARY: look for current official equipment calls outside the single old paper.','severity':'material','owner':'prospect-finder'}]
 h.invoke('qualification-reviewer',mutate_review=gap)
 rt.prepare(h.run,'prospect-finder'); p=rt.read(h.root/'work/active/prospect-finder/packet.json')
 return {'finder_receives_retry_question':'PUBLIC_RETRY_CANARY' in json.dumps(p),'correction_findings':p['inputs']['correction_findings']}

def edge_validation(h):
 h.qualified(); s=rt.load(h.run); b=s['cases']
 b['cases'][0]['routes'][0]['edges']=[{'from':'Applicant','to':'Intermediary','status':'completed_introduction','observed_at':'2026-12-06','claim_id':'c-offer'}, {'from':'Different intermediary','to':'Funder','status':'willingness','observed_at':'2026-12-06','claim_id':'c-offer'}]
 rt.validate_bundle(b)
 return {'disconnected_edges_and_missing_event_dates_accepted':True}

for label, fn in [('omitted_reconciliation',omitted),('human_correction_handoff',correction),('source_check_handoff',source_review_handoff),('supplied_without_context_ref',supplied),('original_supplied_note_missing',original_note_missing),('invitation_unrepresentable',invitation),('material_findings_marked_pass',unresolved),('post_qualification_recovery',recovery),('relationship_edges',edge_validation)]:
 run(label,fn)
