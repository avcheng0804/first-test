import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'tests'))
from test_run_v2 import Mechanics, rt

def run(name, fn):
    t = Mechanics()
    t.setUp()
    try:
        print(json.dumps({'probe': name, 'result': fn(t)}, indent=2))
    except Exception as e:
        print(json.dumps({'probe': name, 'exception': type(e).__name__ + ': ' + str(e)}))
    finally:
        t.tearDown()

def omission(t):
    t.source_passes()
    t.invoke('tracker-reviewer', {'proposals': [t.proposal()], 'unchanged': []})
    t.invoke('reconciliation-reviewer')
    t.human('tracker', 'proposal-one', 'accept')
    s = rt.status(t.run)
    return {'passed': [d['id'] for d in s['decisions'] if d['evidence_gate_current']],
            'covered': [p['decision_id'] for p in rt.load(t.run)['proposals']['proposals']],
            'next_required': s['next_required']}

def correction(t):
    t.checked()
    text = 'The offer is for equipment only. Correct the monitoring-cost claim.'
    t.human('source', 'd-offer', 'needs_correction', reply=text)
    rt.prepare(t.run, 'funding-reviewer')
    packet = rt.read(t.root / 'work/active/funding-reviewer/packet.json')
    return {'human_feedback_in_packet': text in json.dumps(packet), 'correction_findings': packet['inputs']['correction_findings']}

def unchanged_only(t):
    t.source_passes()
    s = rt.load(t.run)
    d = rt.decisions(s['cases'])['d-offer']
    for field in ('Action','Why Review'):
        s['manifest']['tracker']['rows'][0][field] = d[field]
    rt.store(t.run, 'manifest.json', s['manifest'])
    t.invoke('tracker-reviewer', {'proposals':[], 'unchanged':[{'decision_id':'d-offer','row_id':'SYN-001','reason':'All reviewed content retained'}]}, selected=['d-offer'])
    try:
        rt.prepare(t.run, 'reconciliation-reviewer', ['d-offer'])
        review = 'prepared'
    except rt.Blocked as e:
        review = str(e)
    return {'reconciliation_prepare':review,'next_required':rt.status(t.run)['next_required']}

def recovery(t):
    t.qualified()
    t.invoke('source-checker')
    text = 'Search the missing public university-recipient branch before stopping.'
    def failed(r):
        r.update(verdict='needs_correction', findings=[{'requirement':text, 'evidence_or_reproducer':'One-origin public discovery', 'severity':'material', 'owner':'prospect-finder'}])
    t.invoke('qualification-reviewer', mutate_review=failed)
    rt.prepare(t.run, 'prospect-finder')
    packet = rt.read(t.root / 'work/active/prospect-finder/packet.json')
    return {'public_recovery_request_in_packet': text in json.dumps(packet), 'correction_findings': packet['inputs']['correction_findings']}

def context_packets(t):
    t.source_passes()
    rt.prepare(t.run, 'source-checker')
    source = rt.read(t.root / 'work/active/source-checker/packet.json')
    rt.abandon(t.run, 'source-checker')
    rt.prepare(t.run, 'tracker-reviewer')
    tracker = rt.read(t.root / 'work/active/tracker-reviewer/packet.json')
    return {'original_note_in_source_packet': 'SYNTHETIC_CONTEXT_CANARY' in json.dumps(source),
            'source_packet_context': source['inputs']['context'],
            'tracker_input_keys': list(tracker['inputs']),
            'context_result_in_tracker_packet': 'User reported grant; no invitation' in json.dumps(tracker)}

def supplied_unbound(t):
    t.qualified()
    state = rt.load(t.run)
    e = state['cases']['cases'][0]['evidence'][0]
    e.update(locator='safe-note:note-one', retrieval='supplied', passage='User reports a grant; no invitation')
    rt.store(t.run, 'cases.json', state['cases'])
    valid = rt.validate_bundle(state['cases'])
    first = rt.material_fp(state, 'd-offer')
    state['manifest']['context_input']['records'][0]['statement'] = 'Correction: there was no grant.'
    changed = rt.material_fp(state, 'd-offer')
    t.invoke('source-checker')
    return {'bundle_accepted_without_context_ref': valid, 'original_note_change_invalidates': first != changed,
            'supplied_source_passed': rt.source_ready(t.run, rt.load(t.run), 'd-offer')}

def invitation(t):
    t.qualified()
    b = rt.load(t.run)['cases']
    route = b['cases'][0]['routes'][0]
    claim = b['cases'][0]['claims'][0]
    route.update(status='invited', invitation_claim=claim['id'])
    claim.update(claim_type='applicant_invitation', applicant='known-applicant')
    try:
        t.invoke('funding-reviewer', b)
        first = 'accepted'
    except rt.Blocked as e:
        first = str(e)
    rt.abandon(t.run, 'funding-reviewer')
    b['need']['applicant_id'] = 'known-applicant'
    try:
        t.invoke('funding-reviewer', b)
        second = 'accepted'
    except rt.Blocked as e:
        second = str(e)
    return {'without_applicant': first, 'adding_applicant': second}

def stale_coverage(t):
    t.source_passes()
    t.invoke('prospect-finder', {'queries':['new public branch'], 'source_clusters':[], 'candidates':[], 'unverified_leads':[], 'gaps':['This expansion needs coverage review'], 'limits':[]})
    state = rt.load(t.run)
    result = {'coverage_current': rt.reviewed(t.run, state, 'coverage-reviewer', 'discovery'),
              'old_source_gate_current': rt.source_passed(t.run, state, 'd-offer')}
    rt.prepare(t.run, 'tracker-reviewer')
    result['tracker_prepared'] = True
    return result

def material_pass(t):
    t.qualified()
    t.invoke('source-checker')
    def unresolved(r):
        r['findings'] = [{'requirement':'Do not claim current access', 'evidence_or_reproducer':'The decisive terms conflict', 'severity':'material', 'owner':'funding-reviewer', 'disposition':'unresolved'}]
    t.invoke('qualification-reviewer', mutate_review=unresolved)
    t.human('source', 'd-offer', 'evidence_matches')
    return {'source_gate_current_with_unresolved_material_finding': rt.source_passed(t.run, rt.load(t.run), 'd-offer')}

def consolidation(t):
    t.source_passes()
    t.invoke('tracker-reviewer', {'proposals':[t.proposal()], 'unchanged':[]})
    b = rt.load(t.run)['cases']
    b['cases'][0]['decisions'][0]['id'] = 'd-consolidated'
    try:
        t.invoke('funding-reviewer', b)
        ingest_result = 'accepted'
    except Exception as e:
        ingest_result = type(e).__name__ + ': ' + str(e)
    try:
        rt.status(t.run)
        status_result = 'ok'
    except Exception as e:
        status_result = type(e).__name__ + ': ' + str(e)
    m = rt.load(t.run)['manifest']
    return {'ingest_result': ingest_result, 'resume_status_result': status_result,
            'last_receipt_disposition': m['invocations'][-1]['disposition'],
            'owner_output_cleared': not (t.root / 'work/active/funding-reviewer/output.json').exists()}

def budget(t):
    t.qualified()
    # A source checker can make 30 attempts while checking two decisive sources.
    original = t.write
    def spend(path, value):
        if path.name == 'output.json' and path.parent.name == 'source-checker':
            value['usage']['open_attempts'] = 30
        return original(path, value)
    t.write = spend
    try:
        t.invoke('source-checker')
    finally:
        t.write = original
    prepared = rt.prepare(t.run, 'source-checker')
    p = rt.read(t.root / 'work/active/source-checker/packet.json')
    return {'spent_source_checker_opens': sum(x['usage']['open_attempts'] for x in rt.load(t.run)['manifest']['invocations'] if x['role']=='source-checker'),
            'next_prepare_status': prepared['status'], 'packet_has_remaining_budget': 'remaining' in json.dumps(p),
            'packet_verification_policy': p['policy']['verification']}

def views(t):
    t.checked()
    rt.render(t.run)
    text = (t.run / 'views/source-review.md').read_text()
    return {'radar_trigger_in_view': 'Official successor monitoring-call notice' in text,
            'radar_fallback_date_in_view': '2027-03-01' in text,
            'radar_trigger_source_in_view': 'https://example.org/estuary/programs' in text,
            'strategic_reason_in_view': 'Funds the requested monitoring costs.' in text,
            'urgency_basis_in_view': 'No verified application deadline.' in text}

for name, fn in [('missing_tracker_disposition',omission), ('unchanged_cannot_be_reviewed',unchanged_only), ('missing_human_correction',correction),
                 ('missing_public_recovery',recovery), ('missing_original_context',context_packets),
                 ('unbound_supplied_fact',supplied_unbound), ('unreachable_invitation',invitation),
                 ('stale_coverage_advancement',stale_coverage), ('unresolved_finding_pass',material_pass),
                 ('retired_decision_resume',consolidation), ('spent_budget_prepare',budget),
                 ('hidden_decisive_view_fields',views)]:
    run(name, fn)
