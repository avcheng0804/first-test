import sys,json,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2 import Mechanics,rt
results=[]
def scenario(name, fn):
 t=Mechanics();t.setUp()
 try:
  result=fn(t)
  results.append({'scenario':name, **result})
 except Exception as e:
  results.append({'scenario':name,'unexpected_error':repr(e)})
 finally:t.tearDown()
def partial(t):
 t.source_passes()
 t.invoke('tracker-reviewer',{'proposals':[t.proposal()],'unchanged':[]})
 t.invoke('reconciliation-reviewer')
 t.human('tracker','proposal-one','accept')
 s=rt.status(t.run)
 return {'source_passed':[d['id'] for d in s['decisions'] if d['evidence_gate_current']], 'recorded_proposal_decisions':[p['decision_id'] for p in rt.load(t.run)['proposals']['proposals']], 'unchanged':rt.load(t.run)['proposals']['unchanged'],'next_required':s['next_required']}
def human_correction(t):
 t.checked()
 t.human('source','d-offer','needs_correction','Needs correction: HUMAN_CORRECTION_TOKEN the route is closed; retain the past award.')
 rt.prepare(t.run,'funding-reviewer')
 packet=rt.read(t.root/'work/active/funding-reviewer/packet.json')
 return {'human_event_recorded': 'HUMAN_CORRECTION_TOKEN' in (t.run/'human-decisions.jsonl').read_text(),'correction_in_owner_packet':'HUMAN_CORRECTION_TOKEN' in json.dumps(packet),'packet_input_fields':list(packet['inputs'])}
def qual_feedback(t):
 t.qualified();t.invoke('source-checker')
 t.invoke('qualification-reviewer',mutate_review=lambda r:r.update({'verdict':'needs_correction','findings':[{'requirement':'Coverage','evidence_or_reproducer':'PUBLIC_GAP_TOKEN check current research infrastructure funds','severity':'material','owner':'prospect-finder'}]}))
 rt.prepare(t.run,'prospect-finder')
 p=rt.read(t.root/'work/active/prospect-finder/packet.json')
 return {'recorded_public_gap': 'PUBLIC_GAP_TOKEN' in (t.run/'reviews.jsonl').read_text(),'gap_in_finder_packet':'PUBLIC_GAP_TOKEN' in json.dumps(p),'correction_findings':p['inputs']['correction_findings']}
def context_packet(t):
 t.qualified();rt.prepare(t.run,'source-checker')
 p=rt.read(t.root/'work/active/source-checker/packet.json')
 return {'original_note_in_packet':'SYNTHETIC_CONTEXT_CANARY' in json.dumps(p),'derived_record':p['inputs']['context']['records'][0],'input_fields':list(p['inputs'])}
def unbound_supplied(t):
 t.qualified();s=rt.load(t.run)
 e=s['cases']['cases'][0]['evidence'][0]
 e.update({'retrieval':'supplied','locator':'safe-note:note-one','passage':'User reports an invitation.'})
 e.pop('context_ref',None)
 rt.store(t.run,'cases.json',s['cases'])
 t.invoke('source-checker');t.invoke('qualification-reviewer');t.human('source','d-offer','evidence_matches')
 s=rt.load(t.run);old=rt.material_fp(s,'d-offer')
 s['manifest']['context_input']['records'][0]['statement']='Correction: no invitation was made.'
 rt.store(t.run,'manifest.json',s['manifest'])
 s=rt.load(t.run)
 return {'bundle_valid':rt.validate_bundle(s['cases']),'fingerprint_unchanged':old==rt.material_fp(s,'d-offer'),'source_gate_still_current':rt.source_passed(t.run,s,'d-offer')}
def invitation(t):
 t.qualified();b=rt.load(t.run)['cases'];b['cases'][0]['routes'][0].update({'status':'invited','invitation_claim':'c-offer'})
 b['cases'][0]['claims'][0].update({'claim_type':'applicant_invitation','applicant':'applicant-one'})
 try:rt.validate_bundle(b);result='accepted'
 except rt.Blocked as e:result=str(e)
 return {'init_need_fields':list(b['need']),'invitation_result':result,'reason':'init creates no applicant_id; revise-need changes only text and revision; Funding Reviewer cannot add it'}
def material_pass(t):
 t.qualified();t.invoke('source-checker')
 t.invoke('qualification-reviewer',mutate_review=lambda r:r.update({'findings':[{'requirement':'Eligibility','evidence_or_reproducer':'REVIEW_BLOCKER_TOKEN: known applicant rule conflicts with current action','severity':'material','owner':'funding-reviewer','disposition':'unresolved'}]}))
 t.human('source','d-offer','evidence_matches');rt.render(t.run)
 return {'gate_passed':rt.source_passed(t.run,rt.load(t.run),'d-offer'),'unresolved_material_finding_recorded':'REVIEW_BLOCKER_TOKEN' in (t.run/'reviews.jsonl').read_text(),'finding_in_review_view':'REVIEW_BLOCKER_TOKEN' in (t.run/'views/source-review.md').read_text()}
def retire_decision(t):
 t.source_passes();t.invoke('tracker-reviewer',{'proposals':[t.proposal()],'unchanged':[]})
 b=rt.load(t.run)['cases'];b['cases']=b['cases'][1:]
 try:t.invoke('funding-reviewer',b);ingest='returned normally'
 except Exception as e:ingest=repr(e)
 try:rt.status(t.run);status='returned normally'
 except Exception as e:status=repr(e)
 return {'correction_ingest':ingest,'status_after':status,'remaining_decisions':list(rt.decisions(rt.load(t.run)['cases'])),'proposals_still_present':[p['decision_id'] for p in rt.load(t.run)['proposals']['proposals']]}
def no_results(t):
 t.invoke('prospect-finder',{'queries':['a bounded search'],'source_clusters':[],'candidates':[],'unverified_leads':[],'gaps':[],'limits':['No funded comparator or current offer found.']})
 t.invoke('coverage-reviewer');t.invoke('context-researcher',{'availability':'mock','records':[],'limits':[]})
 t.invoke('funding-reviewer',{'need':rt.load(t.run)['manifest']['public_need'],'cases':[]})
 return {'next_required':rt.status(t.run)['next_required']}
for n,f in [('partial_reconciliation_closes',partial),('human_correction_lost',human_correction),('qualification_gap_lost',qual_feedback),('source_checker_lacks_original_note',context_packet),('supplied_evidence_without_context_binding',unbound_supplied),('invitation_unreachable',invitation),('material_finding_with_pass',material_pass),('retired_decision_breaks_resume',retire_decision),('honest_zero_result',no_results)]:scenario(n,f)
def hidden_review_fields(t):
 t.checked();rt.render(t.run)
 text=(t.run/'views/source-review.md').read_text()
 return {'fallback_date_shown':'2027-03-01' in text,'radar_source_shown':'https://example.org/estuary/programs' in text,'strategic_value_shown':'Funds the requested monitoring costs.' in text,'urgency_shown':'No verified application deadline.' in text}
scenario('important_review_fields_hidden',hidden_review_fields)
print(json.dumps(results,indent=2))
