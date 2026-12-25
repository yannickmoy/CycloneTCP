"""Derive explicitly supplementary MQTT-SN trace=0 profiles; preserve the runner's default DEBUG profile as unresolved."""
import argparse,pathlib,json,sys,shlex,subprocess,shutil,concurrent.futures,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.run.resolve();out=args.out.resolve();out.mkdir();run=out/'run';run.mkdir();shutil.copyfile(parent/'why3.conf',run/'why3.conf');old_manifest=json.load((parent/'run-inputs.json').open());items=json.load((b/'trace-noops-contexts.json').open());profiles={};extra={parent/'run-inputs.json',parent/'why3.conf',run/'why3.conf',pathlib.Path(__file__)}
for file in sorted({t['file'] for t in items}):
 for rel in [file,file[:-2]+'.h']:assert v.digest(r/rel)==old_manifest['fingerprint']['sha256'][rel]
 profile=run/file.replace('/','__');(profile/'config').mkdir(parents=True);cfg=profile/'config/net_config.h';old_cfg=parent/file.replace('/','__')/'config/net_config.h';text=old_cfg.read_text()
 if file.startswith('mqtt_sn/'):
  assert text.count('#define MQTT_SN_TRACE_LEVEL 5')==1;text=text.replace('#define MQTT_SN_TRACE_LEVEL 5','#define MQTT_SN_TRACE_LEVEL 0')
 cfg.write_text(text);profiles[file]={'config':str(cfg),'sha256':v.digest(cfg),'parent_config':str(old_cfg),'parent_sha256':v.digest(old_cfg),'override':{'MQTT_SN_TRACE_LEVEL':0} if file.startswith('mqtt_sn/') else {}};extra|={cfg,old_cfg}
v.write_json(run/'run-inputs.json',{'kind':'supplementary_low_trace_replay','fingerprint':old_manifest['fingerprint'],'parent_manifest':{'path':str(parent/'run-inputs.json'),'sha256':v.digest(parent/'run-inputs.json')},'profiles':profiles,'note':'Inherited source fingerprint only; generated configuration/commands explicitly derived. Not a verify_codebase startup manifest. Default MQTT-SN debug-file profile remains trace5 and unproved; this supplementary profile cannot register those targets.'});extra.add(run/'run-inputs.json')
def rewrite(argv):return [x.replace(str(parent),str(run)) for x in argv]
commands=[];native_commands=[]
for file in profiles:
 profile=run/file.replace('/','__');source=parent/file.replace('/','__')/'native-command.txt';native=rewrite(shlex.split(source.read_text()));(profile/'native-command.txt').write_text(shlex.join(native)+'\n');extra|={source,profile/'native-command.txt'};native_commands.append((profile,native))
for t in items:
 fn=t['fn'];source_target=parent/t['file'].replace('/','__')/fn;target=run/t['file'].replace('/','__')/fn;target.mkdir();(target/'eva'/fn).mkdir(parents=True)
 if (source_target/'interfaces').exists():shutil.copytree(source_target/'interfaces',target/'interfaces')
 shutil.copyfile(source_target/'eva'/fn/'entry.c',target/'eva'/fn/'entry.c');wp_source=source_target/'command.txt';eva_source=source_target/'eva'/fn/'command.txt';wp=rewrite(shlex.split(wp_source.read_text()));eva=rewrite(shlex.split(eva_source.read_text()));(target/'command.txt').write_text(shlex.join(wp)+'\n');(target/'eva'/fn/'command.txt').write_text(shlex.join(eva)+'\n');extra|={wp_source,eva_source,source_target/'eva'/fn/'entry.c',target/'eva'/fn/'entry.c',target/'command.txt',target/'eva'/fn/'command.txt'}|set((source_target/'interfaces').glob('*.c'))|set((target/'interfaces').glob('*.c'));commands.append((t,target,eva,wp))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
def independent(job):
 t,target,eva,wp=job;fn=t['fn'];v.command_run(eva,target/'eva'/fn);v.command_run(wp,target);g=json.load((target/'report.json').open());assert g;assert len({x['goal'] for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(target/'command.log').read_text())==[str(len(g))];assert len(g)==(1 if t['void'] else 2) and all(x['passed'] for x in g);assert not any('_assert_rte' in x['goal'] for x in g);res={'function':fn,'profile':'supplementary_low_trace','goals':g};v.write_json(target/'result.json',res);print('low trace',fn,len(g),'Valid',flush=True);return res
def companion(mode):
 cmd=['python3',str(b/('verify_trace_noops_'+mode+'.py')),'--run',str(run),'--out',str(out/mode)];p=subprocess.run(cmd,capture_output=True,text=True);print('low trace',mode,p.returncode,p.stdout,p.stderr,flush=True);return {'mode':mode,'exit':p.returncode}
try:
 for profile,a in native_commands:v.command_run(a,profile,'native-syntax')
 with concurrent.futures.ThreadPoolExecutor(2) as pool:independent_results=list(pool.map(independent,commands))
 with concurrent.futures.ThreadPoolExecutor(4) as pool:companions=list(pool.map(companion,['context','dependencies','native','native_contexts']))
 v.write_json(out/'result.json',{'profile':'supplementary_low_trace','independent':independent_results,'companions':companions,'source_parent':str(parent),'changes_to_default_selectors':False})
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e);raise
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status);assert before==after
if any(x['exit'] for x in companions):raise SystemExit(1)
