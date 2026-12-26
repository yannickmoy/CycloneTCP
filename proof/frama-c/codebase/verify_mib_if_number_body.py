"""Check interface counts with the actual private default-context getter in an annotation-only amalgamation."""
import argparse,pathlib,sys,json,shlex,re,subprocess,hashlib,concurrent.futures,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;config=w/'config';config.mkdir();h=config/'net_config.h';h.write_text((profile/'config/net_config.h').read_text()+'\n#undef IF_MIB_SUPPORT\n#define IF_MIB_SUPPORT ENABLED\n#undef MIB2_SUPPORT\n#define MIB2_SUPPORT ENABLED\n#undef MIB2_IF_GROUP_SUPPORT\n#define MIB2_IF_GROUP_SUPPORT ENABLED\n');jobs=[]
spec=r'''/*@
 requires \initialized(&netDefaultContext);
 requires netDefaultContext!=\null;
 requires \object_pointer(netDefaultContext);
 requires \valid_read(&netDefaultContext->numInterfaces);
 requires \initialized(&netDefaultContext->numInterfaces);
 requires \valid(&value->integer);
 terminates \true;
 exits \false;
 assigns value->integer \from netDefaultContext->numInterfaces,indirect:value,indirect:netDefaultContext;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures \initialized(&value->integer);
 ensures value->integer==(int32_t)\old(netDefaultContext->numInterfaces);
*/'''
def replace(s,fn,prefix,new):
 i=s.index(prefix+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
for file,fn in [('mibs/if_mib_impl.c','ifMibGetIfNumber'),('mibs/mib2_impl_if.c','mib2GetIfNumber')]:
 d=w/fn;d.mkdir();view=d/'view';view.mkdir();net=view/'net.c';original=(r/'core/net.c').read_text();s=replace(original,'netGetDefaultContext','NetContext *','');assert v.verify.tokens(original)==v.verify.tokens(s);net.write_text(s)
 for source in [file,file[:-2]+'.h']:
  old=(r/source).read_text();new=replace(old,fn,'error_t ',spec);assert v.verify.tokens(old)==v.verify.tokens(new)
  if source.endswith('.c'):new=new.replace('#include "'+file[:-2]+'.h"',f'#include "{view/pathlib.Path(file).with_suffix(".h").name}"')
  (view/pathlib.Path(source).name).write_text(new)
 unit=d/'unit.c';unit.write_text(f'#include "{net}"\n#undef TRACE_LEVEL\n#include "{view/pathlib.Path(file).name}"\n');originalunit=d/'original-unit.c';originalunit.write_text(f'#include "core/net.c"\n#undef TRACE_LEVEL\n#include "{file}"\n')
 nativefile=profile/'native-command.txt';native=shlex.split(nativefile.read_text());native=[x.replace(str(profile/'config'),str(config)) for x in native];native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]=str(originalunit);old=subprocess.check_output(native,cwd=r);native[-1]=str(unit);new=subprocess.check_output(native,cwd=r);assert old==new
 # Check selected function bodies also match their original separately preprocessed units.
 checks=[]
 for source,name in [(file,fn),('core/net.c','netGetDefaultContext')]:
  native[-1]=source;single=subprocess.check_output(native,cwd=r).decode();merged=new.decode();ss=next(x for x in v.verify.inventory.definitions(single) if x['name']==name) if hasattr(v.verify,'inventory') else None
  import inventory
  ss=next(x for x in inventory.definitions(single) if x['name']==name);mm=next(x for x in inventory.definitions(merged) if x['name']==name);assert v.verify.tokens(single[ss['start']:ss['end']])==v.verify.tokens(merged[mm['start']:mm['end']]);checks.append(name)
 v.write_json(d/'native.json',{'amalgamation_preprocessing_identical':True,'selected_bodies_match_separate_units':checks,'sha256':hashlib.sha256(new).hexdigest()})
 src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(unit);a=[x.replace(str(profile/'config'),str(config)) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=['-inline-calls','netGetDefaultContext']
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
 a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-wp-alias-vars','netDefaultContext','-wp-print'];jobs.append((fn,d,src,a,view,unit,originalunit))
def task(job):
 fn,d,src,a,view,unit,originalunit=job;extra={src,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',h,unit,originalunit}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(d/'result.json',{'goals':g,'accepted_general':False,'all_wp_goals_passed':all(x['passed'] for x in g)});print(fn,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  return all(x['passed'] for x in g)
 print(fn,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
if not all(passed):raise SystemExit(1)
