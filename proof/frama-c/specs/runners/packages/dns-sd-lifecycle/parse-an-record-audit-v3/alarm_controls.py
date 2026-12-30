"""Synthetic and exact captured-log controls for conservative runtime-cut recognition."""
from pathlib import Path
import argparse,json,hashlib
from validate import stream_log,recognized_target_exit
p=argparse.ArgumentParser();p.add_argument('--actual-log',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
cases=[('valid',"  assertion 'rte,mem_access' got status valid.\n",False),('invalid',"  assertion 'rte,mem_access' got status invalid (stopping propagation).\n",True),('unknown',"  assertion 'rte,initialization' got status unknown.\n",True),('generic-stop',"  stopping propagation after invalid storage\n",True),('named-false-only',"  assertion 'negative_post' got status invalid (stopping propagation).\n",False)]
rows=[]
for name,line,want in cases:
 q=a.out/(name+'.log');q.write_text(line+'[eva:final-states] Values at end of function dnsSdResponderParseAnRecord:\n  context ∈ {0}\n');r=stream_log(q);assert bool(r['runtime_cut_lines'])is want and recognized_target_exit(r['target_end_blocks']);rows.append({'name':name,'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'runtime_cut_lines':r['runtime_cut_lines'],'expected_cut':want})
r=stream_log(a.actual_log);assert r['runtime_cut_lines'] and recognized_target_exit([b for b in r['target_end_blocks']if b['function']=='dnsSdResponderParseAnRecord'])
(a.out/'result.json').write_text(json.dumps({'controls':rows,'actual_log':str(a.actual_log),'actual_log_sha256':hashlib.sha256(a.actual_log.read_bytes()).hexdigest(),'actual_runtime_cuts':r['runtime_cut_lines'],'actual_surviving_target_exit':True,'scope':'Read-only classification evidence. A runtime cut coexisting with an exit is nonpositive for a general false-control reachability claim. No new target execution.'},indent=2)+'\n')
