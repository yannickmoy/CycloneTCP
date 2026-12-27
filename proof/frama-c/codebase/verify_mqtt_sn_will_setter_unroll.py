"""Finite caller dependency replay with kernel loop unfolding; no source or contract edits."""
import argparse,pathlib,json,sys,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();a=json.loads((parent/'eva/command.json').read_text());a=[x.replace(str(parent/'eva'),str(d/'eva')) for x in a];a[a.index('-then'):a.index('-then')]=['-ulevel','33'];a+=['-then','-print','-ocode',str(d/'transformed.c')];extra={pathlib.Path(__file__),parent/'eva/command.json'}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 status='complete'
 try:v.command_run(a,d/'eva',timeout=180)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status=str(e)
 rows=[];p=d/'eva/properties.csv'
 if p.exists():rows=[x for x in csv.DictReader(p.open(),delimiter='\t') if x['function'] in ['mqttSnClientSetWillMessage','proofEvaGeneratedEntry']];v.write_json(d/'eva/properties.json',rows)
 pre=[x for x in rows if x['property kind'].startswith('precondition of mqttSnClientSetWillMessage')];ca=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];fr=[x for x in rows if x['function']=='mqttSnClientSetWillMessage' and x['property kind']=='from clause'];result={'status':status,'preconditions':dict(collections.Counter(x['status'] for x in pre)),'caller_assertions':dict(collections.Counter(x['status'] for x in ca)),'from':fr,'kernel_unroll':33,'independent_replayed':False,'source_and_contracts_unchanged':True,'reason':'Inspected From output reports SELF on copied bytes. Kernel unfolding exposes overwrites for the finite caller lengths, rather than adding an old-output dependency to the contract. This is bounded caller evidence, not a universal dependency proof.'};v.write_json(d/'result.json',result);print(result,flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
