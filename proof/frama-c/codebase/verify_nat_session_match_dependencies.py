import argparse,pathlib,json,csv,shlex,sys,subprocess,collections,time
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir()
for item in json.load((b/'nat-session-match-contexts.json').open()):
 file,fn=item['file'],item['fn']
 out=w/fn;out.mkdir();profile=run/file.replace('/','__');d=profile/fn;entry=d/'eva'/fn;src=entry/'command.txt'
 for _ in range(120):
  if src.exists():break
  time.sleep(1)
 extra={src,entry/'entry.c',profile/'config/net_config.h',profile/'native-command.txt',run/'why3.conf'};extra.update((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(src.read_text());a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];v.command_run(a,out)
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-nat-session-match-next/before'/file);two=subprocess.check_output(a,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'command_before':a});after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after});assert before==after;rs=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));print(fn,'From',dict(collections.Counter(x['status'] for x in rs if x['function']==fn and x['property kind']=='from clause')),'controls',dict(collections.Counter(x['status'] for x in rs if x['function'] in ['proofSessionInboundShort', 'proofSessionOutboundShort', 'proofSessionInboundSymbolic', 'proofSessionOutboundSymbolic', 'proofEvaGeneratedEntry'] and x['property kind']=='user assertion')),flush=True)
