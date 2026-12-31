from pathlib import Path
import argparse,json,hashlib,subprocess,shlex,re,resource,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();r=Path.cwd();here=Path(__file__).parent;prior=a.prior.resolve();assert json.loads((prior.parent/'native2-full/freeze.json').read_text())['unchanged'];identity=json.loads((prior/'native-identity.json').read_text());assert len(identity['definitions'])==18 and identity['selected_definition_count']==9
raw=shlex.split((a.baseline/'ipv6__slaac_misc.c/native-command.txt').read_text());flags=[x for x in raw[:-1] if x!='-fsyntax-only']+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];before=json.loads((a.capture/'inputs-before.json').read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();stages=[];objects={}
def run(name,cmd):
 d=a.out/name;d.mkdir();(d/'argv.json').write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
 with (d/'stdout.log').open('x') as out,(d/'stderr.log').open('x') as err:rc=subprocess.run(cmd,cwd=r,stdout=out,stderr=err,timeout=100,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
 (d/'status.json').write_text(json.dumps({'exit':rc})+'\n');stages.append({'name':name,'exit':rc});(a.out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');assert rc==0,(name,rc)
for label,tree in [('original',r.parent),('candidate',a.prepared.resolve()/'project')]:
 objs=[]
 for source in identity['selection']:
  obj=prior/(label+'-'+source.replace('/','_')+'.o');assert obj.is_file();assert before[str(obj.resolve())]==sha(obj);objs.append(str(obj));objects[str(obj)]={'resolved':str(obj.resolve()),'sha256':sha(obj)}
 cmd=flags[:1]+['-I'+str(tree/'CycloneTCP'),'-I'+str(tree/'Common')]+flags[1:];binary=a.out/(label+'-updates.bin')
 run(label+'-deps',cmd+['-M','-MT','proof_inputs',str(here/'native.c')])
 run(label+'-build',cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter',*objs,str(here/'native.c'),'-Wl,--gc-sections','-o',str(binary)])
 run(label+'-ldd',['ldd',str(binary)]);ldd=(a.out/(label+'-ldd/stdout.log')).read_text();assert 'not found' not in ldd
 libs={}
 for path in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',ldd,re.M):
  p=Path(path).resolve();assert before[str(p)]==sha(p);libs[str(p)]=sha(p)
 digest=sha(binary);run(label+'-updates',[str(binary),'updates']);assert sha(binary)==digest
 assert (a.out/(label+'-updates/stdout.log')).read_text()=='UPDATES primary=1 matching_rows=2 preferred=300000 valid=7200000\n';assert (a.out/(label+'-updates/stderr.log')).read_bytes()==b''
 (a.out/(label+'-runtime.json')).write_text(json.dumps({'binary_sha256':digest,'dependencies':libs},indent=2)+'\n')
(a.out/'result.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'primary_calls_per_view':1,'observed_updated_rows_per_view':2,'native_source':str(here/'native.c'),'fixture_sha256':sha(here/'native.c'),'prior_identity_sha256':sha(prior/'native-identity.json'),'actual_objects':objects,'qualified_scope':'Additional finite initialized duplicate-row update observation with real Linux clock; no ordinary registered-interface/network reachability or universal frame/alias claim.'},indent=2)+'\n');os.sync()
