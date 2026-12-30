"""Replay the actual next-address search with all three checked callee bodies inlined."""
import argparse,pathlib,json,sys,shlex,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--context',action='store_true');args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();file='dhcp/dhcp_server_misc.c';fn='dhcpServerGetNextIpAddr';profile=run/'dhcp__dhcp_server_misc.c';d=profile/fn;src=d/'command.txt';helpers=['dhcpServerFindBindingByIpAddr','dhcpServerIsIpAddrInPool','swapInt32'];view=out/'view';(view/'dhcp').mkdir(parents=True);mapping={}
fp=json.load((run/'run-inputs.json').open())['fingerprint'];assert all(v.digest(r/x)==fp['sha256'][x] for x in [file,file[:-2]+'.h']);g=json.load((d/'report.json').open());checks=[x for x in g if any('call_'+name in x['goal'] and '_requires' in x['goal'] for name in helpers)];assert checks and all(x['passed'] for x in checks);v.write_json(out/'modular-caller-preconditions.json',checks)
for original,destination,names in [(r/file,view/file,helpers[:2]),(r/(file[:-2]+'.h'),view/(file[:-2]+'.h'),helpers[:2]),(r.parent/'Common/cpu_endian.c',view/'cpu_endian.c',['swapInt32']),(r.parent/'Common/cpu_endian.h',view/'cpu_endian.h',['swapInt32'])]:
 s=original.read_text();modified=s;removed=[]
 for name in names:
  if original.suffix=='.c':i=next(x['start'] for x in inventory.definitions(modified) if x['name']==name)
  else:
   signature=('DhcpServerBinding *' if name=='dhcpServerFindBindingByIpAddr' else 'bool_t ' if name=='dhcpServerIsIpAddrInPool' else 'uint32_t ')+name+'(';i=modified.index(signature)
  start=modified.rfind('/*@',0,i);assert start>=0 and not modified[modified.index('*/',start)+2:i].strip();removed.append({'function':name,'contract':modified[start:i]});modified=modified[:start]+modified[i:]
 assert v.verify.tokens(s)==v.verify.tokens(modified);destination.write_text(modified);mapping[str(original)]={'original_sha256':v.digest(original),'view':str(destination),'view_sha256':v.digest(destination),'removed_contracts':removed,'c_tokens_identical':True}
v.write_json(out/'view-map.json',mapping);extra={run/'run-inputs.json',src,d/'report.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()}|set(view.rglob('*.c'))|set(view.rglob('*.h'))
def adapt(a):
 i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace('-cpp-extra-args=','-cpp-extra-args=-I'+str(view)+' ')
 for i,x in enumerate(a):
  if x.endswith('.c'):
   path=pathlib.Path(x).resolve()
   if path==(r/file).resolve():a[i]=str(view/file)
   elif path==(r.parent/'Common/cpu_endian.c').resolve():a[i]=str(view/'cpu_endian.c')
 if str(view/'cpu_endian.c') not in a:a.insert(a.index('-then'),str(view/'cpu_endian.c'))
 a[1:1]=['-cpp-command','gcc -C -E','-cpp-frama-c-compliant'];i=a.index('-then');a[i:i]=['-inline-calls',','.join(helpers)];assert '-inline-stmt-contracts' not in a;return a
a=adapt(shlex.split(src.read_text()));a[a.index('-rte-initialized')+1]=','.join([fn]+helpers);a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');names=[fn]
if args.context:
 es=d/'eva'/fn/'command.txt';entry=d/'eva'/fn/'entry.c';extra|={es,entry};e=adapt(shlex.split(es.read_text()));e[e.index('-rte-select')+1]=','.join([fn]+helpers);e[e.index('-rte-initialized')+1]=','.join([fn]+helpers);e[e.index('-report-csv')+1]=str(out/'eva-properties.csv');e[e.index('-save')+1]=str(out/'eva.sav');i=e.index('-eva');e[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');names+=["proofEvaGeneratedEntry"];c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')];a=e+['-then']+c
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')],out,'parse');s=(out/'parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];assert all(name+'(' not in body for name in helpers);assert 'requires' not in body and 'ensures' not in body;v.write_json(out/'body-view.json',{'helpers_inlined':helpers,'callee_statement_contracts_absent':True,'caller_contract_retained':True,'modular_preconditions_checked':len(checks)})
n=shlex.split((profile/'native-command.txt').read_text());native=[]
for original,modified in [(file,str(view/file)),(str(r.parent/'Common/cpu_endian.c'),str(view/'cpu_endian.c'))]:
 first=list(n);first[-1]=original;v.command_run(first,out,'native-'+pathlib.Path(original).stem);first.remove('-fsyntax-only');first[1:1]=['-E','-P'];one=subprocess.check_output(first,cwd=r);second=list(first);second[1:1]=['-I'+str(view)];second[-1]=modified;two=subprocess.check_output(second,cwd=r);assert one==two;native.append({'source':original,'view':modified,'preprocessing_identical':True,'commands':[first,second]})
v.write_json(out/'native.json',native);v.command_run(a,out);g=json.load((out/'report.json').open());rows=[]
if args.context:rows=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in names]
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'goals':g,'properties':rows,'context':args.context,'scope':'Actual checked helper C bodies inlined without statement contracts; caller contract and original executable C retained. Separate from the modular initialization obligations.'});print('actual-body',args.context,len(g),sum(x['passed'] for x in g),dict(collections.Counter(x['status'] for x in rows)),flush=True);assert before==after and g and all(x['passed'] for x in g)
if args.context:assert rows and all(x['status']=='Valid' for x in rows)
