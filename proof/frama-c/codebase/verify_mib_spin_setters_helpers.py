"""Replay the actual compare/increment helper under every selected MIB profile."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();results=[]
for t in json.load((b/'mib-spin-setters-contexts.json').open()):
 d=w/t['fn'];d.mkdir();profile=run/t['file'].replace('/','__');target=profile/t['fn'];src=target/'command.txt';a=shlex.split(src.read_text());extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__)}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='mibTestAndIncSpinLock'
 a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status)
 assert before==after
 if status.get('error'):raise RuntimeError(status['error'])
 g=json.load((d/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(d/'report.json'),str(d/'command.log'),'--functions','mibTestAndIncSpinLock']));res={'profile':t['fn'],'goals':g,'integrity':integrity};v.write_json(d/'result.json',res);results.append(res);print(t['fn'],len(g),'helper goals valid',flush=True)
v.write_json(w/'result.json',results)
