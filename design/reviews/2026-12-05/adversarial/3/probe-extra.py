import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'tests'))
from test_run_v2 import Mechanics,rt

def test(label,fn):
 h=Mechanics();h.setUp()
 try: print(json.dumps({'probe':label,'result':fn(h)},indent=2))
 finally:h.tearDown()

def empty(h):
 h.invoke('prospect-finder',{'queries':['bounded public search'],'source_clusters':[],'candidates':[],'unverified_leads':[],'gaps':[],'limits':['No supported candidate found within budget.']})
 h.invoke('coverage-reviewer');h.invoke('context-researcher',{'availability':'mock','records':[],'limits':[]})
 h.invoke('funding-reviewer',{'need':rt.load(h.run)['manifest']['public_need'],'cases':[]})
 return {'next_required':rt.status(h.run)['next_required']}

def no_change(h):
 h.source_passes();s=rt.load(h.run)
 row=s['manifest']['tracker']['rows'][0];d=rt.decisions(s['cases'])['d-offer']
 row.update({k:d[k] for k in ['Action','Why Review']});rt.store(h.run,'manifest.json',s['manifest'])
 h.invoke('tracker-reviewer',{'proposals':[],'unchanged':[{'decision_id':'d-offer','row_id':'SYN-001','reason':'Owner action already matches.'}]},selected=['d-offer'])
 err=None
 try:rt.prepare(h.run,'reconciliation-reviewer',selected=['d-offer'])
 except rt.Blocked as e:err=str(e)
 return {'next_required':rt.status(h.run)['next_required'],'fresh_review_blocked':err}

def partial_panel(h):
 h.checked();rt.panel(h.run,reason='user_request');receipt=h.panel_receipt();receipt['invocations']=receipt['invocations'][:7];receipt['additional_open_attempts']=5
 h.write(h.root/'partial.json',receipt)
 err=None
 try:rt.panel(h.run,complete=h.root/'partial.json')
 except rt.Blocked as e:err=str(e)
 m=rt.load(h.run)['manifest']
 return {'receipt_failure':err,'declared_completed_invocations':7,'reported_opens':5,'recorded_panel_invocations':len(m.get('panel_invocations',[])),'recorded_panel_opens':m.get('panel_open_attempts',0)}

for label,fn in [('empty_search_terminal',empty),('unchanged_fresh_review',no_change),('partial_panel_accounting',partial_panel)]:test(label,fn)
