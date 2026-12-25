import argparse,pathlib,json,csv,shlex,sys,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir()
for item in json.load((b/'ipv4-host-setters-contexts.json').open()):
 file,fn=item['file'],item['fn'];out=w/fn;out.mkdir();profile=run/file.replace('/','__');d=profile/fn;entry=d/'eva'/fn;src=entry/'command.txt'
 extra={src,entry/'entry.c',profile/'config/net_config.h',profile/'native-command.txt',run/'why3.conf'}|set((d/'interfaces').glob('*.c'));maintained=b/'contexts'/('ipv4_host_setters_'+fn+'.c');view=out/'entry.c';view.write_text(maintained.read_text());extra|={maintained,view};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
 try:
  a=[str(view) if x==str(entry/'entry.c') else x for x in shlex.split(src.read_text())];assert str(view) in a;a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');closure=list(dict.fromkeys([fn,'ipv4SetHostAddrEx','netLock','netUnlock','osAcquireMutex','osReleaseMutex']));
  for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=','.join(closure)
  i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];v.command_run(a,out)
  a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-ipv4-host-setters-next/before'/file);two=subprocess.check_output(a,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'command_before':a})
 except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status)
 assert before==after
 if status.get('error'):raise RuntimeError(status['error'])
 rs=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));print(fn,'From',dict(collections.Counter(x['status'] for x in rs if x['function']==fn and x['property kind']=='from clause')),'controls',dict(collections.Counter(x['status'] for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion')),flush=True)
