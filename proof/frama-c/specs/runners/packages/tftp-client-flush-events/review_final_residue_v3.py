"""Read-only initial/final goal comparison, preserving exact identities and cuts."""
from pathlib import Path
import argparse,json,hashlib,collections
p=argparse.ArgumentParser();p.add_argument('--initial',type=Path,required=True);p.add_argument('--final',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(P):
 out={}
 for c in J(P/'commands.json'):
  f=P/(c['name']+'.json');rec={'exit':c['exit'],'timeout':c['timeout'],'complete':False,'log_sha256':H(P/c['name']/'command.log')}
  if f.exists():
   rec['json_sha256']=H(f)
   try:g=J(f)
   except ValueError:g=None
   if c['exit']==0 and not c['timeout']and isinstance(g,list)and g:
    assert all(type(x.get('passed'))is bool and x['passed']==(x.get('verdict')=='valid')for x in g);assert len({(x['goal'],x.get('behavior',''))for x in g})==len(g)
    rec.update(complete=True,total=len(g),valid=sum(x['passed']for x in g),unproved=[x for x in g if not x['passed']],new_quiet_obligations=[x for x in g if any(k in x['property']or k in x['goal']for k in ['quiet_entry','complete_error','rejected_error','state_preserved','state_storage','state_initialized','loop_assigns'])])
  out[c['name']]=rec
 return out
initial=read(z.initial.resolve());final=read(z.final.resolve());result={'initial':initial,'final':final,'qualification':'Each run retains its own exact goal identities. No arithmetic aggregation across changed annotations or renumbered schedules. New invariant/frame/ensures rows are obligations; a modular caller result assumes the candidate target contract. Combined rows are only the saved finite entry context, not independent closure. Missing/incomplete JSON never establishes a cut.','reviewed':False,'accepted':False,'certified':False};(O/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print({n:(x.get('valid'),x.get('total'),x['complete'])for n,x in final.items()})
