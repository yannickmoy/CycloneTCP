"""Replay actual block setters and callers for all seven compiled capacity branches."""
import argparse,pathlib,json,sys,subprocess,concurrent.futures,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--jobs',type=int,default=2);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();sizes=[16,36,68,132,260,516,1028];names=['coapClientSetTxBlockSize','coapClientSetRxBlockSize'];driver=b/'verify_coap_block_sizes_body.py';extra={driver,pathlib.Path(__file__).resolve(),run/'run-inputs.json',run/'why3.conf'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);tasks=[(size,None) for size in sizes]+[(size,fn) for size in sizes for fn in names]
def execute(task):
 size,fn=task;d=out/(str(size)+'-'+(fn or 'independent'));a=[sys.executable,str(driver),'--run',str(run),'--out',str(d),'--size',str(size)]
 if fn:a+=['--context',fn]
 p=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180);(out/(d.name+'.log')).write_text(p.stdout);assert p.returncode==0,(a,p.stdout);g=json.load((d/'report.json').open());assert g and all(x['passed'] for x in g);result={'size':size,'function':fn,'goals':len(g),'valid':sum(x['passed'] for x in g)}
 if fn:
  rows=json.load((d/'properties.json').open());dead=[x for x in rows if x['status']=='Dead'];unknown=[x for x in rows if x['status'] not in ['Valid','Dead']];result.update(properties=rows,dead_excluded=dead,unresolved=unknown)
  assert not unknown,unknown
  # The second helper return and clamp store are unreachable when maximum SZX 6 already covers all selected values.
  assert not dead or size==1028,(size,dead)
  if dead:
   assert len(dead)==2 and all(x['function']==fn for x in dead),dead
   assert sum(x['property kind']=='mem_access' and 'Szx' in x['property'] for x in dead)==1,dead
   assert sum(x['property kind']=='initialization' and 'blockSize_' in x['property'] for x in dead)==1,dead
  controls=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];assert len(controls)==25 and all(x['status']=='Valid' for x in controls);result['control_count']=25
 print(size,fn or 'independent',len(g),'goals',flush=True);return result
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
 for result in pool.map(execute,tasks):results.append(result)
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':results,'scope':'Seven explicitly selected capacities, all unsigned input sizes per independent contract, plus finite caller contexts. Expected unreachable clamp-store guards are excluded from positive context counts at maximum capacity.'});assert before==after
