"""Check the actual empty no-RTOS osDeleteEvent body in each selected profile."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'event-deinit-contexts.json').open()):
 d=out/t['fn'];d.mkdir();profile=run/t['file'].replace('/','__');target=profile/t['fn'];src=target/'command.txt';a=shlex.split(src.read_text());assert any(pathlib.Path(x).resolve()==(r.parent/'Common/os_port_none.c').resolve() for x in a if x.endswith('.c'))
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='osDeleteEvent'
 a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-then','-print','-ocode',str(d/'parsed.c')];extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:v.command_run(a,d)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;g=json.load((d/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(d/'report.json'),str(d/'command.log'),'--functions','osDeleteEvent','--allow-no-rte','osDeleteEvent']));s=(d/'parsed.c').read_text();i=s.rindex('void osDeleteEvent(');a=s.index('\n{',i);z=s.index('\n}',a)+2;body=s[a:z];assert re.fullmatch(r'\{\s*(?:return;\s*)?\}',body.strip());result={'profile':t['fn'],'goals':g,'integrity':integrity,'parsed_body':body,'scope':'Actual no-RTOS empty event-deletion implementation; explicit no-direct-RTE exception. No general RTOS deletion or synchronization theorem.'};v.write_json(d/'result.json',result);results.append(result);print(t['fn'],len(g),'helper goals pass',flush=True)
v.write_json(out/'result.json',{'profiles':results})
