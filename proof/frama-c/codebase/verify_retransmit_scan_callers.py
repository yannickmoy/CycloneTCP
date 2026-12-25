"""Discharge remaining IGMP/MLD retransmission scan caller requirements in saved Eva contexts."""
import sys,pathlib,shlex,json,collections,csv,argparse
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--run',type=pathlib.Path,required=True);parser.add_argument('--out',type=pathlib.Path,required=True);args=parser.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();items=[(x['file'],x['name']) for x in json.load((b/'retransmit-scans-targets.json').open())]
for file,fn,*_ in items:
 out=w/fn;out.mkdir();src=run/file.replace('/','__')/fn/'eva'/fn/'combined/command.txt';before=v.inputs({src});v.write_json(out/'inputs-before.json',before)
 a=shlex.split(src.read_text());a[a.index('-wp-fct')+1]='proofEvaGeneratedEntry';a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-then'):a.index('-then')]=['-wp-prop','@requires,@assert'];v.command_run(a,out)
 gs=json.load((out/'report.json').open());print(fn,len(gs),sum(x['passed'] for x in gs),flush=True)
 rs=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));print(dict(collections.Counter(x['status'] for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='precondition of '+fn)),flush=True)
 checks=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and (x['property kind']=='precondition of '+fn or x['property kind']=='user assertion')];assert gs and all(x['passed'] for x in gs);assert len({(x['goal'],x.get('behavior')) for x in gs})==len(gs);assert checks and all(x['status']=='Valid' for x in checks);v.write_json(out/'result.json',{'function':fn,'checks':checks,'goals':gs});after=v.inputs({src});v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after});assert before==after
