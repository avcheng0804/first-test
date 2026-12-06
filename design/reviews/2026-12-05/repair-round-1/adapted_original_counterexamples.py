"""Replays the original defects with only current contract/setup adaptations."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2 import Mechanics, rt
results={}
def run(name,fn):
 h=Mechanics();h.setUp()
 try:results[name]=fn(h)
 except rt.Blocked as e:results[name]={'blocked':str(e)}
 finally:h.tearDown()
def supplied(h):
 h.qualified();b=rt.load(h.run)['cases'];b['cases'][0]['evidence'][0].update(retrieval='supplied',locator='safe-note:note-one');rt.validate_bundle(b)
 return {'accepted_unbound':True}
def originals(h):
 h.qualified();b=rt.load(h.run)['cases'];b['cases'][0]['evidence'][0].update(retrieval='supplied',locator='safe-note:note-one',context_ref='ctx-one');h.invoke('funding-reviewer',b);rt.prepare(h.run,'source-checker');p=rt.read(h.root/'work/active/source-checker/packet.json');return {'original_present':'SYNTHETIC_CONTEXT_CANARY' in rt.canonical(p),'source_ids':p['inputs']['supplied_context']['extractions'][0]['source_ids']}
def correction(h):
 h.checked();h.human('source','d-offer','needs_correction',reply='Correct HUMAN_CORRECTION_CANARY: claim applies to equipment only.');rt.prepare(h.run,'funding-reviewer');p=rt.read(h.root/'work/active/funding-reviewer/packet.json');return {'owner_sees_exact_request':'HUMAN_CORRECTION_CANARY' in rt.canonical(p),'owner_sees_prior':bool(p['inputs']['corrections'][0]['prior_artifact'])}
def missing_disposition(h):
 h.source_passes();result=h.reconciliation([h.proposal()]);result['dispositions'].pop();h.invoke('tracker-reviewer',result);return {'accepted_missing':True}
def scope(h):
 h.source_passes();h.invoke('prospect-finder',{'queries':['new competing mechanism'],'source_clusters':[],'candidates':[],'unverified_leads':[],'gaps':['needs new whole result review'],'limits':[]});return rt.prepare(h.run,'tracker-reviewer')
def disconnected(h):
 h.qualified();b=rt.load(h.run)['cases'];r=b['cases'][0]['routes'][0];r.update(subject_id='applicant',destination_id='funder',status='documented_path',usable=False,edges=[{'from':'applicant','to':'intermediary-A','status':'contact','observed_at':'2026-12-06','event_date':'unknown','claim_id':'c-offer'},{'from':'intermediary-B','to':'funder','status':'contact','observed_at':'2026-12-06','event_date':'unknown','claim_id':'c-offer'}]);rt.validate_bundle(b);return {'disconnected_accepted':True}
def panel(h):
 h.checked();rt.panel(h.run,reason='user_request');r=h.panel_receipt();r.update(unresolved_material_findings=1,material_finding_ids=['original-finding'],additional_open_attempts=10);h.write(h.root/'panel.json',r)
 try:rt.panel(h.run,complete=h.root/'panel.json')
 except rt.Blocked as e:error=str(e)
 try:rt.panel(h.run,complete=h.root/'panel.json')
 except rt.Blocked:pass
 m=rt.load(h.run)['manifest'];return {'completion_error':error,'calls':len(m['panel_invocations']),'opens':sum(x['open_attempts'] for x in m['panel_effort'].values())}
def bundle_scope(h):
 h.source_passes();s=rt.load(h.run);c=s['cases']['cases'][0];c['claims'].append({'id':'unpassed-claim','deps':[],'classification':'unknown','scope':'unpassed','statement':'CANARY_NOT_SOURCE_PASSED','limits':'unpassed'});d=copy.deepcopy(c['decisions'][0]);d.update(id='unpassed-decision',outcome='hold',blocker='Hold for facts',deps=['unpassed-claim']);c['decisions'].append(d);p=rt.eligible_bundle(s,['d-offer']);return {'unselected_claim_present':'CANARY_NOT_SOURCE_PASSED' in rt.canonical(p)}
def conditional(h):
 h.checked();h.human('source','d-offer','evidence_matches',reply='Evidence matches for Synthetic Aurora Fund only if the offer is extended; otherwise hold.');return {'conditional_passed':True}
for name,fn in [('F01_missing_ref',supplied),('F01_original_visible',originals),('F02_human_return',correction),('F03_omission',missing_disposition),('F06_scope_reopened',scope),('F08_disconnected',disconnected),('F10_rejected_panel_cost',panel),('F11_original_canary',bundle_scope),('F12_conditional_prefix',conditional)]:run(name,fn)
Path('adapted-original-results.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
