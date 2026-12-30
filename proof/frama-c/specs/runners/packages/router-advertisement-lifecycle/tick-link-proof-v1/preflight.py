import argparse,pathlib,json,shlex,subprocess,importlib.util,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--setup',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();a.out.mkdir();r=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;adapter=here.parent/'original-body-adapter-v3/lane_importer.py';sp=importlib.util.spec_from_file_location('lane',adapter);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.upstream()
text=(a.setup/'imported/effective.c').read_text();rows=u.extract(text);bindings={}
for name in ['osGetSystemTime','ipv6GetLinkLocalAddrState','ndpRouterAdvTick','ndpRouterAdvLinkChangeEvent']:
 hit=[x for x in rows if x['function']==name];assert len(hit)==1 and hit[0]['definition'];bindings[name]={'effective_contract':hit[0]['body'],'sha256':hashlib.sha256(hit[0]['raw'].encode()).hexdigest()}
assert 'ensures' not in bindings['osGetSystemTime']['effective_contract']
assert '\\false' in bindings['ndpRouterAdvTick']['effective_contract'] and 'quiet_scope' in bindings['ndpRouterAdvTick']['effective_contract']
consume=json.loads((a.setup/'imported/resolved/project-consumption.json').read_text());assert consume['body_source']=='original profile-resolved C, not a normalized-C reparse'
(a.out/'effective-bindings.json').write_text(json.dumps({'bindings':bindings,'consumption':consume},indent=2)+'\n')
raw=shlex.split((a.baseline/'ipv6__ndp_router_adv_misc.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only'];results=[]
for name,path in [('profile',here.parent/'tick-link-fixtures-v1/profile.c'),('entry',here.parent/'tick-link-fixtures-v1/entry.c')]:
 cmd=native+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-Wno-unused-variable','-Wno-unused-but-set-variable','-fsyntax-only',str(path)]
 (a.out/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(name+'.log')).open('w') as stream:rc=subprocess.run(cmd,cwd=r,stdout=stream,stderr=subprocess.STDOUT).returncode
 results.append({'name':name,'exit':rc});assert rc==0,(name,rc)
(a.out/'status.json').write_text(json.dumps({'exit':0,'strict':results,'four_unique_merged_definition_contracts':True},indent=2)+'\n');os.sync();print('Preflight passed')
