"""Check invalid arguments and zero-count address copies with actual logical-interface and no-RTOS bodies."""
import argparse,pathlib,sys,json,shlex,re,subprocess,hashlib,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;names=['netGetMacAddr','netGetEui64'];specs={}
for fn in names:
 out='macAddr' if 'Mac' in fn else 'eui64';width=6 if 'Mac' in fn else 8;active=f'interface!=\\null && {out}!=\\null'
 specs[fn]=f'''/*@
 requires {active} ==> \\valid_read(&interface->netContext);
 requires {active} ==> \\initialized(&interface->netContext);
 requires {active} ==> \\valid_read(interface->netContext);
 requires {active} ==> \\initialized(&interface->netContext->numInterfaces);
 requires {active} ==> interface->netContext->numInterfaces==0;
 requires {active} ==> \\valid_read(&interface->{out});
 requires {active} ==> \\initialized(&interface->{out});
 requires {active} ==> \\initialized(interface->{out}.b+(0..{width-1}));
 requires {active} ==> \\valid({out});
 requires {active} ==> ({out}==&interface->{out} || \\separated({out},&interface->{out}));
 requires {active} ==> \\separated({out},&interface->netContext);
 terminates \\true;
 exits \\false;
 behavior invalid:
  assumes interface==\\null || {out}==\\null;
  assigns \\result \\from indirect:interface,indirect:{out};
  ensures \\result==ERROR_INVALID_PARAMETER;
 behavior copy:
  assumes {active};
  assigns *{out} \\from interface->{out},indirect:interface,indirect:{out},indirect:interface->netContext,indirect:interface->netContext->numInterfaces;
  assigns \\result \\from indirect:interface,indirect:{out};
  ensures \\result==NO_ERROR;
  ensures \\initialized({out});
  ensures \\forall integer k;0<=k<{width} ==> {out}->b[k]==\\old(interface->{out}.b[k]);
 complete behaviors;
 disjoint behaviors;
*/'''
def replace(s,fn,prefix,spec):
 i=s.index(prefix+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+spec+'\n'+s[i:]
for file in ['net.c','net.h','nic.c','nic.h']:
 original=(r/'core'/file).read_text();s=original
 if file.startswith('net.'):
  for fn in names:s=replace(s,fn,'error_t ',specs[fn])
 else:
  s=replace(s,'nicGetLogicalInterface','NetInterface *','')
  if file=='nic.c':
   i=s.index('NetInterface *nicGetLogicalInterface(');end=s.index('\n}',i)+2;body=s[i:end];body=re.sub(r'/\*@.*?\*/',lambda m:'\n'*m.group().count('\n'),body,flags=re.S);needle='   NetContext *context;';assert needle in body;body=body.replace(needle,needle+'\n   /*@ ghost NetInterface *start=interface; */');needle='   for(i = 0; i < context->numInterfaces; i++)';assert needle in body;body=body.replace(needle,r'''   /*@ loop invariant i==0;
       loop invariant context->numInterfaces==0;
       loop invariant interface==start;
       loop assigns i,interface;
       loop variant 0;
   */
'''+needle);s=s[:i]+body+s[end:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 for h in ['net.h','nic.h']:s=s.replace('#include "core/'+h+'"',f'#include "{view/h}"')
 (view/file).write_text(s)
iface=view/'callee-contracts.c';s=(target/'interfaces/callee-contracts.c').read_text()
for h in ['net.h','nic.h']:s=s.replace('#include "core/'+h+'"',f'#include "{view/h}"')
iface.write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P']
for file in ['net.c','nic.c']:
 native[-1]='core/'+file;orig=subprocess.check_output(native,cwd=r);native[-1]=str(view/file);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
jobs=[]
for fn in names:
 d=w/fn;d.mkdir();src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'net.c');a=[str(iface) if x.endswith('/interfaces/callee-contracts.c') else x for x in a];a[a.index('-then'):a.index('-then')]=[str(view/'nic.c'),'core/ethernet.c','-inline-calls','nicGetLogicalInterface']
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
 a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-wp-alias-vars','MAC_UNSPECIFIED_ADDR','-wp-print'];jobs.append((fn,d,src,a))
def task(job):
 fn,d,src,a=job;extra={src,pathlib.Path(__file__),target/'interfaces/callee-contracts.c',run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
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
