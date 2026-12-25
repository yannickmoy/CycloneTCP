"""Recheck actual packed header setter obligations in each wrapper's feature profile."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'coap-header-wrappers-contexts.json').open()):
 fn=item['fn'];w=out/fn;w.mkdir();profile=run/item['file'].replace('/','__');src=profile/fn/'command.txt';a=shlex.split(src.read_text())
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=item['callee']
 a[a.index('-wp-report-json')+1]=str(w/'report.json');a[a.index('-wp-session')+1]=str(w/'session');extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((profile/fn/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
 try:v.command_run(a,w)
 finally:
  after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
 g=json.load((w/'report.json').open());assert g and len(g)==int(re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())[0]);result={'wrapper':fn,'callee':item['callee'],'goals':g,'inputs_unchanged':True};v.write_json(w/'result.json',result);results.append(result);print(fn,item['callee'],sum(x['passed'] for x in g),len(g),flush=True)
v.write_json(out/'result.json',{'profiles':results});raise SystemExit(0 if all(x['passed'] for y in results for x in y['goals']) else 1)
