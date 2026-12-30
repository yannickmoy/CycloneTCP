"""Verify actual no-RTOS locking bodies, including readable readonly contexts."""
import argparse,pathlib,json,sys,shlex,subprocess,re,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'ipv4-host-setters-contexts.json').open()):
 fn=t['fn'];d=out/fn;d.mkdir();profile=run/'ipv4__ipv4.c';target=profile/fn;src=target/'command.txt';a=shlex.split(src.read_text());names=['netLock','netUnlock','osAcquireMutex','osReleaseMutex'];assert any(pathlib.Path(x).resolve()==(r.parent/'Common/os_port_none.c').resolve() for x in a if x.endswith('.c'))
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
 a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-then','-print','-ocode',str(d/'parsed.c')];extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__)}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:v.command_run(a,d)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
 g=json.load((d/'report.json').open());assert g and all(x['passed'] for x in g) and {x['function'] for x in g}==set(names);assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];res={'function':fn,'goals':g,'inputs_unchanged':True,'empty_body_exceptions':['osAcquireMutex','osReleaseMutex'],'scope':'Actual no-RTOS bodies; netLock/netUnlock require readable context only; no locking/concurrency guarantee for other backends.'};v.write_json(d/'result.json',res);results.append(res);print(fn,len(g),'actual helper goals pass',flush=True)
v.write_json(out/'result.json',{'profiles':results})
