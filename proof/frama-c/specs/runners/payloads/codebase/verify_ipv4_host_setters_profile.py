"""Derive and replay a four-entry IPv4 address-list profile from pinned source commands."""
import argparse,pathlib,json,sys,shlex,subprocess,shutil,concurrent.futures,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.run.resolve();out=args.out.resolve();out.mkdir();run=out/'run';run.mkdir();profile=run/'ipv4__ipv4.c';(profile/'config').mkdir(parents=True);cfg=profile/'config/net_config.h';parent_cfg=parent/'ipv4__ipv4.c/config/net_config.h';cfg.write_text('#include "'+str(parent_cfg)+'"\n#undef IPV4_ADDR_LIST_SIZE\n#define IPV4_ADDR_LIST_SIZE 4\n');shutil.copyfile(parent/'why3.conf',run/'why3.conf');old_manifest=json.load((parent/'run-inputs.json').open());v.write_json(run/'run-inputs.json',{'kind':'derived_capacity_replay','fingerprint':old_manifest['fingerprint'],'parent_manifest':{'path':str(parent/'run-inputs.json'),'sha256':v.digest(parent/'run-inputs.json')},'profile':{'IPV4_ADDR_LIST_SIZE':4,'config':str(cfg),'config_sha256':v.digest(cfg)},'note':'Source fingerprint inherited only; generated configuration and commands explicitly derived below. This is not a verify_codebase startup manifest.'})
extra={parent/'run-inputs.json',parent/'why3.conf',parent_cfg,cfg,run/'run-inputs.json',run/'why3.conf',pathlib.Path(__file__)};items=json.load((b/'ipv4-host-setters-contexts.json').open());commands=[]
def rewrite(argv):return [x.replace(str(parent),str(run)) for x in argv]
source=parent/'ipv4__ipv4.c/native-command.txt';native=rewrite(shlex.split(source.read_text()));(profile/'native-command.txt').write_text(shlex.join(native)+'\n');extra|={source,profile/'native-command.txt'}
for t in items:
 fn=t['fn'];source_target=parent/'ipv4__ipv4.c'/fn;target=profile/fn;target.mkdir();(target/'eva'/fn).mkdir(parents=True)
 if (source_target/'interfaces').exists():shutil.copytree(source_target/'interfaces',target/'interfaces')
 shutil.copyfile(source_target/'eva'/fn/'entry.c',target/'eva'/fn/'entry.c');wp_source=source_target/'command.txt';eva_source=source_target/'eva'/fn/'command.txt';wp=rewrite(shlex.split(wp_source.read_text()));eva=rewrite(shlex.split(eva_source.read_text()));(target/'command.txt').write_text(shlex.join(wp)+'\n');(target/'eva'/fn/'command.txt').write_text(shlex.join(eva)+'\n');extra|={wp_source,eva_source,source_target/'eva'/fn/'entry.c',target/'eva'/fn/'entry.c'}|set((source_target/'interfaces').glob('*.c'))|set((target/'interfaces').glob('*.c'));commands.append((fn,target,eva,wp))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
def independent(job):
 fn,target,eva,wp=job;v.command_run(eva,target/'eva'/fn);v.command_run(wp,target);g=json.load((target/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(target/'command.log').read_text())==[str(len(g))];res={'function':fn,'capacity':4,'goals':g};v.write_json(target/'result.json',res);print('capacity4',fn,len(g),sum(x['passed'] for x in g),flush=True);return res
def companion(mode):
 cmd=['python3',str(b/('verify_ipv4_host_setters_'+mode+'.py')),'--run',str(run),'--out',str(out/mode)]+(['--capacity','4'] if mode=='native' else []);p=subprocess.run(cmd,capture_output=True,text=True);print('capacity4',mode,p.returncode,p.stdout,p.stderr,flush=True);return {'mode':mode,'exit':p.returncode}
try:
 v.command_run(native,out,'native-syntax')
 with concurrent.futures.ThreadPoolExecutor(2) as pool:independent_results=list(pool.map(independent,commands))
 with concurrent.futures.ThreadPoolExecutor(4) as pool:companions=list(pool.map(companion,['context','dependencies','helpers','native','native_contexts']))
 v.write_json(out/'result.json',{'capacity':4,'independent':independent_results,'companions':companions,'source_parent':str(parent)})
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e);raise
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status);assert before==after
if any(not all(x['passed'] for x in z['goals']) for z in independent_results) or any(x['exit'] for x in companions):raise SystemExit(1)
