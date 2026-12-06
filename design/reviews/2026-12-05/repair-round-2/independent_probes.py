import copy, json, shutil, sys, traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2 import Mechanics, rt
from test_run_v2_repairs import Repairs

HERE=Path(__file__).parent
RESULTS={}
def run(name, fn):
    h=Repairs(); h.setUp()
    try: RESULTS[name]=fn(h)
    except Exception as e: RESULTS[name]={'unexpected_error':repr(e),'traceback':traceback.format_exc()}
    finally:
        out=HERE/'probe-artifacts'/name
        shutil.copytree(h.run,out,dirs_exist_ok=True)
        if (h.root/'work/active').exists(): shutil.copytree(h.root/'work/active',out/'active',dirs_exist_ok=True)
        h.tearDown()

def finding(review, owner='tracker-reviewer', target=None, fp=None, token='RECON_FIX_TOKEN'):
    review['verdict']='needs_correction'
    review['findings']=[{'id':'recon-issue','requirement':'Matching must be correct','evidence_or_reproducer':token,'severity':'material','owner':owner,'affected_versions':{target or review['target_id']:fp or review['fingerprint']},'disposition':'open','residual_dissent':''}]

def recon_return(h):
    h.source_passes(); h.invoke('tracker-reviewer',h.reconciliation([h.proposal()]))
    h.invoke('reconciliation-reviewer',mutate_review=finding)
    try:rt.prepare(h.run,'tracker-reviewer')
    except rt.Blocked as e:
        explicit_error=None
        try:rt.prepare(h.run,'tracker-reviewer',['d-offer','d-award'])
        except rt.Blocked as ex:explicit_error=str(ex)
        return {'default_prepare_error':str(e),'explicit_selection_prepare_error':explicit_error,'correction_record':rt.load(h.run)['manifest']['corrections'],'status':rt.status(h.run)}
    packet=rt.read(h.root/'work/active/tracker-reviewer/packet.json')
    delivered=packet['inputs']['corrections']
    rt.abandon(h.run,'tracker-reviewer')
    prop=h.proposal();prop['match_basis']='Corrected matching record after RECON_FIX_TOKEN'
    h.invoke('tracker-reviewer',h.reconciliation([prop]),mutate_output=h.response)
    h.invoke('reconciliation-reviewer',mutate_output=h.response)
    try: h.human('tracker','proposal-one','accept'); error=None
    except rt.Blocked as e:error=str(e)
    return {'owner_corrections':delivered,'raw_finding_reaches_owner':'RECON_FIX_TOKEN' in rt.canonical(packet),'corrections_after_fresh_pass':rt.status(h.run)['corrections'],'acceptance_error':error}

def unselected_findings(h):
    h.source_passes();h.invoke('tracker-reviewer',h.reconciliation([h.proposal()]))
    fp=rt.material_fp(rt.load(h.run),'d-award')
    h.invoke('reconciliation-reviewer',mutate_review=lambda r:finding(r,target='d-award',fp=fp,token='UNSELECTED_PRIVATE_CONTEXT_TOKEN planned introduction to unrelated funder'))
    rt.prepare(h.run,'tracker-reviewer',['d-offer'])
    packet=rt.read(h.root/'work/active/tracker-reviewer/packet.json')
    return {'selected':packet['inputs']['decisions'],'unselected_token_present':'UNSELECTED_PRIVATE_CONTEXT_TOKEN' in rt.canonical(packet),'through':list(packet['inputs']['correction_findings'])}

def actual_failure_render(h):
    h.qualified()
    def failed(r):
        r['verdict']='hold'
        for check in r['checked_sources']:check.update(retrieval='failed',observation='FRESH_SOURCE_FAILED_TOKEN: official server refused access')
    h.invoke('source-checker',mutate_review=failed)
    rt.render(h.run)
    view=(h.run/'views/source-review.md').read_text()
    return {'failure_shown':'FRESH_SOURCE_FAILED_TOKEN' in view,'historical_success_shown':'Retrieval: success' in view,'view':view}

def held_end(h):
    h.source_passes();result=h.reconciliation([h.proposal()])
    result['proposals']=[]
    result['dispositions'][0].update(kind='hold',question='HOLD_TOKEN: Resolve identity of this record',owner='funding-reviewer')
    result['dispositions'][0].pop('proposal_id')
    h.invoke('tracker-reviewer',result);h.invoke('reconciliation-reviewer')
    rt.render(h.run)
    return {'next_required':rt.status(h.run)['next_required'],'decisions':rt.status(h.run)['decisions'],'dispositions':rt.status(h.run)['dispositions']}

def panel_packet(h):
    h.checked();rt.panel(h.run,reason='user_request');receipt=h.panel_receipt()
    receipt.update(unresolved_material_findings=1,material_finding_ids=['finding-one'])
    report=h.run/receipt['invocations'][-1]['report_path']
    report.write_text('MATERIAL_PANEL_TOKEN: The rationale incorrectly treats the offer as paying operating costs. Correct the material rationale and verify costs.')
    h.write(h.root/'panel.json',receipt);rt.panel(h.run,record=h.root/'panel.json')
    rt.prepare(h.run,'source-checker',budget_class='panel_repair')
    first=rt.read(h.root/'work/active/source-checker/packet.json');rt.abandon(h.run,'source-checker')
    rt.prepare(h.run,'funding-reviewer',budget_class='panel_repair')
    owner=rt.read(h.root/'work/active/funding-reviewer/packet.json')
    return {'first_finding_body_present':'MATERIAL_PANEL_TOKEN' in rt.canonical(first),'owner_finding_body_present':'MATERIAL_PANEL_TOKEN' in rt.canonical(owner),'panel_inputs':owner['inputs']['panel_repair'],'owner_corrections':owner['inputs']['corrections']}

def downgrade_material(h):
    h.source_passes();state=rt.load(h.run)
    versions={key:rt.material_fp(state,key) for key in ('d-offer','d-award')}
    def material(r):
        if r['target_id']=='c-offer':
            finding(r,owner='funding-reviewer',token='MULTI_UNRESOLVED_TOKEN')
            r['findings'][0]['affected_versions']=versions
    h.invoke('source-checker',mutate_review=material)
    before={key:rt.source_passed(h.run,rt.load(h.run),key) for key in versions}
    def downgrade(r):
        if r['target_id']=='c-offer':
            finding(r,owner='funding-reviewer',token='MULTI_UNRESOLVED_TOKEN')
            r['verdict']='pass';r['findings'][0].update(affected_versions=versions,severity='minor',disposition='accepted_minor')
    try:h.invoke('source-checker',mutate_review=downgrade)
    except rt.Blocked as error:
        state=rt.load(h.run)
        return {'expected_rejection':str(error),'before':before,'after':{key:rt.source_passed(h.run,state,key) for key in versions},'all_targets_in_correction':set(state['manifest']['corrections'][0]['affected_versions'])==set(versions),'remaining_open_findings_d_award':rt.open_findings(h.run,state,'d-award')}
    state=rt.load(h.run)
    return {'before':before,'after':{key:rt.source_passed(h.run,state,key) for key in versions},'remaining_open_findings_d_award':rt.open_findings(h.run,state,'d-award'),'corrections':state['manifest']['corrections']}

def material_terms_render(h):
    h.qualified();bundle=rt.load(h.run)['cases']
    bundle['cases'][0]['opportunities'][0]['terms']='CANONICAL_TERMS_TOKEN: award capped at 1000; equipment only'
    bundle['cases'][0]['opportunities'][0]['application_dates']='CANONICAL_DATES_TOKEN: closes 2026-12-20'
    h.invoke('funding-reviewer',bundle);rt.render(h.run)
    view=(h.run/'views/source-review.md').read_text()
    return {'terms_shown':'CANONICAL_TERMS_TOKEN' in view,'dates_shown':'CANONICAL_DATES_TOKEN' in view}

def compound_scope(h):
    h.checked();state=rt.load(h.run)
    raw={'mode':'fixture','reply':'Pass d-offer. Hold d-award because UNSELECTED_REPLY_CONTEXT_TOKEN describes a private route.','attribution':'Synthetic person','host_event_ref':'compound-probe','observed_at':'2026-12-06','mappings':[{'gate':'source','target_id':'d-offer','decision':'evidence_matches','quote':'Pass d-offer.','reason':'Explicit named choice','interpretation':'explicit_unconditional','displayed_scope':'Current d-offer','fingerprint':rt.material_fp(state,'d-offer')}]}
    h.write(h.root/'compound.json',raw);rt.human(h.run,h.root/'compound.json');rt.prepare(h.run,'tracker-reviewer',['d-offer']);packet=rt.read(h.root/'work/active/tracker-reviewer/packet.json')
    return {'selected':packet['inputs']['decisions'],'unselected_reply_present':'UNSELECTED_REPLY_CONTEXT_TOKEN' in rt.canonical(packet),'approval_reply':packet['inputs']['source_approvals'][0]['reply']}

for name,fn in [('F02_reconciliation_return',recon_return),('F11_unselected_findings',unselected_findings),('F09_fresh_source_failure_view',actual_failure_render),('F03_held_end',held_end),('F10_panel_finding_packet',panel_packet),('F05_material_downgrade',downgrade_material),('F09_canonical_terms_view',material_terms_render),('F11_compound_reply_scope',compound_scope)]:run(name,fn)
(HERE/'independent-probe-results.json').write_text(json.dumps(RESULTS,indent=2)+'\n')
print(json.dumps(RESULTS,indent=2))
