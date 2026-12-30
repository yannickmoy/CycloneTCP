import argparse,pathlib,json,shlex,subprocess,importlib.util,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--setup',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();a.out.mkdir();r=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;adapter=here.parent/'original-body-adapter-v5/lane_importer.py';sp=importlib.util.spec_from_file_location('lane',adapter);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.upstream()
text=(a.setup/'parse/effective.c').read_text();rows=u.extract(text);bindings={}
for name in ['nicGetLogicalInterface','ipv6GenerateLinkLocalAddr','slaacGenerateLinkLocalAddr','slaacLinkChangeEvent']:
 hit=[x for x in rows if x['function']==name];assert len(hit)==1 and hit[0]['definition'];bindings[name]={'effective_contract':hit[0]['body'],'sha256':hashlib.sha256(hit[0]['raw'].encode()).hexdigest()}
assert 'manual_scope' in bindings['slaacLinkChangeEvent']['effective_contract'];assert 'copied_interface' in bindings['slaacLinkChangeEvent']['effective_contract'];assert 'zero_table_scope' in bindings['nicGetLogicalInterface']['effective_contract'];assert 'permanent_scope' in bindings['slaacGenerateLinkLocalAddr']['effective_contract'];assert 'initialized_words' in bindings['ipv6GenerateLinkLocalAddr']['effective_contract']
consume=json.loads((a.setup/'parse/resolved/project-consumption.json').read_text());assert consume['body_source']=='original profile-resolved C, not a normalized-C reparse'
(a.out/'effective-bindings.json').write_text(json.dumps({'bindings':bindings,'consumption':consume},indent=2)+'\n')
raw=shlex.split((a.baseline/'ipv6__slaac_misc.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only'];results=[]
for name,path,exceptions in [('profile',here/'profile.c',[]),('entry',here.parent/'slaac-link-generator-v3/entry.c',['-Wno-unused-variable','-Wno-unused-but-set-variable']),('native',here.parent/'slaac-link-generator-native-v1/native.c',[])]:
 cmd=native+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+exceptions+['-fsyntax-only',str(path)]
 (a.out/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(name+'.log')).open('w') as stream:rc=subprocess.run(cmd,cwd=r,stdout=stream,stderr=subprocess.STDOUT).returncode
 results.append({'name':name,'exit':rc,'warning_exceptions':exceptions});assert rc==0,(name,rc)
cmd=native+['-dM','-E',str(here/'profile.c')];(a.out/'macros-argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
with (a.out/'macros.log').open('x') as stream:rc=subprocess.run(cmd,cwd=r,stdout=stream,stderr=subprocess.STDOUT).returncode
assert rc==0
(a.out/'status.json').write_text(json.dumps({'exit':0,'strict':results,'four_unique_merged_definition_contracts':True},indent=2)+'\n');os.sync();print('Preflight passed')
