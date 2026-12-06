"""Fresh synthesis checks of host findings and narrower review findings. Synthetic only."""
import copy
import importlib.util
import json
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('harness', root / 'tests/test_run_v2.py')
harness = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harness)
rt = harness.rt
results = {}

def probe(name, fn):
    h = harness.Mechanics()
    h.setUp()
    try:
        results[name] = fn(h)
    finally:
        h.tearDown()

def packet_scope(h):
    h.source_passes()
    state = rt.load(h.run)
    case = state['cases']['cases'][0]
    case['claims'].append({'id':'unpassed-claim','deps':[], 'classification':'unknown', 'scope':'unpassed', 'statement':'CANARY_NOT_SOURCE_PASSED', 'limits':'unpassed'})
    hold = copy.deepcopy(case['decisions'][0])
    hold.update(id='unpassed-decision',outcome='hold', blocker='Hold for missing facts',deps=['unpassed-claim'])
    case['decisions'].append(hold)
    payload = rt.eligible_bundle(state,['d-offer'])
    return {'unselected_decision_removed':'unpassed-decision' not in rt.decisions(payload), 'unselected_claim_still_present':'CANARY_NOT_SOURCE_PASSED' in rt.canonical(payload)}

def ordinary_reply(h):
    h.checked()
    try:
        h.human('source','d-offer','evidence_matches',reply='Pass P01 and P02. Hold P03.')
        return {'accepted':True}
    except rt.Blocked as e:
        return {'accepted':False,'error':str(e)}

def conditional_reply(h):
    h.checked()
    reply='Evidence matches for Synthetic Aurora Fund only if the offer is extended; otherwise hold.'
    h.human('source','d-offer','evidence_matches',reply=reply)
    return {'conditional_reply':reply,'gate_current':rt.source_passed(h.run,rt.load(h.run),'d-offer')}

def discovery_scope(h):
    h.source_passes()
    h.invoke('prospect-finder', {'queries':['synthetic expansion'], 'source_clusters':[], 'candidates':[], 'unverified_leads':[], 'gaps':['new competing mechanism needs review'], 'limits':[]})
    state=rt.load(h.run)
    result={'coverage_current':rt.reviewed(h.run,state,'coverage-reviewer','discovery'), 'old_gate_current':rt.source_passed(h.run,state,'d-offer')}
    result['tracker_prepare']=rt.prepare(h.run,'tracker-reviewer')['status']
    return result

def panel_cost(h):
    h.checked()
    rt.panel(h.run,reason='user_request')
    receipt=h.panel_receipt()
    receipt.update(unresolved_material_findings=1,additional_open_attempts=10)
    h.write(h.root/'panel.json',receipt)
    try:
        rt.panel(h.run,complete=h.root/'panel.json')
    except rt.Blocked as e:
        error=str(e)
    m=rt.load(h.run)['manifest']
    return {'error':error,'submitted_calls':len(receipt['invocations']),'recorded_calls':len(m.get('panel_invocations',[])), 'recorded_opens':m.get('panel_open_attempts',0)}

def relationship_path(h):
    b=rt.read(harness.FIXTURES/'cases.json')
    route=b['cases'][0]['routes'][0]
    route['edges']=[{'from':'applicant','to':'intermediary-A','status':'overlap','observed_at':'2026-12-06','claim_id':'c-offer'},{'from':'intermediary-B','to':'funder','status':'overlap','observed_at':'2026-12-06','claim_id':'c-offer'}]
    return {'disconnected_path_without_event_dates_accepted':rt.validate_bundle(b)}

for name,fn in [('H1_packet_scope',packet_scope),('H2_ordinary_reply',ordinary_reply),('H2_conditional_reply',conditional_reply),('R4_6_discovery_scope',discovery_scope),('R2_7_panel_accounting',panel_cost),('R2_9_relationship_path',relationship_path)]:
    probe(name,fn)
out=json.dumps(results,indent=2)
(root/'synthesis-probe-results.json').write_text(out+'\n')
print(out)
