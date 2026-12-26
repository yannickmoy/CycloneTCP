"""Check established TCP connection counts with the actual private default-context getter."""
import argparse,pathlib,sys,json,shlex,re,subprocess,hashlib,concurrent.futures,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;config=w/'config';config.mkdir();h=config/'net_config.h';h.write_text((profile/'config/net_config.h').read_text()+'\n#undef TCP_MIB_SUPPORT\n#define TCP_MIB_SUPPORT ENABLED\n#undef MIB2_SUPPORT\n#define MIB2_SUPPORT ENABLED\n#undef MIB2_TCP_GROUP_SUPPORT\n#define MIB2_TCP_GROUP_SUPPORT ENABLED\n');jobs=[]
def replace(s,fn,prefix,new):
 i=s.index(prefix+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
# Generate field-level requirements, permitting output overlap with socket-table fields.
def contract(fn):
 mib2=fn.startswith('mib2');cell='netDefaultContext->socketTable[j]';out='&value->gauge32'
 stream='('+cell+'.type==SOCKET_TYPE_STREAM || !\\separated('+out+',&'+cell+'.type))'
 guards=[('type','\\true')]
 if mib2:
  local='('+cell+'.localIpAddr.length!=sizeof(Ipv6Addr) || !\\separated('+out+',&'+cell+'.localIpAddr.length))'
  remote='('+cell+'.remoteIpAddr.length!=sizeof(Ipv6Addr) || !\\separated('+out+',&'+cell+'.remoteIpAddr.length))'
  guards += [('localIpAddr.length',stream),('remoteIpAddr.length',stream+' && '+local),('state',stream+' && '+local+' && '+remote)]
 else:guards += [('state',stream)]
 facts=[]
 for field,guard in guards:
  for predicate in ['valid_read','initialized']:facts.append('\\forall integer j; 0<=j<SOCKET_MAX_COUNT ==> ('+guard+' ==> \\'+predicate+'(&'+cell+'.'+field+'))')
 req=['\\initialized(&netDefaultContext)','netDefaultContext!=\\null','\\object_pointer(netDefaultContext)','\\valid('+out+')','\\separated('+out+',&netDefaultContext)']+facts
 reads=['netDefaultContext->socketTable[0 .. SOCKET_MAX_COUNT-1].'+field for field,_ in guards]
 # Guard each optional field dependency to retain unread/uninitialized inactive fields.
 # Dependencies conservatively cover every table field; guarded validity and initialization requirements stay unchanged.
 reads=['netDefaultContext->socketTable[0 .. SOCKET_MAX_COUNT-1].'+field for field,guard in guards]
 deps=','.join(reads+['indirect:'+x for x in reads]+['indirect:value','indirect:netDefaultContext'])
 spec='/*@\n'+'\n'.join(' requires '+x+';' for x in req)+'\n terminates \\true;\n exits \\false;\n assigns value->gauge32 \\from '+deps+';\n assigns \\result \\from \\nothing;\n ensures \\result==NO_ERROR;\n ensures \\initialized(&value->gauge32);\n ensures value->gauge32<=SOCKET_MAX_COUNT;\n*/'
 invariants=['0<=i<=SOCKET_MAX_COUNT','context==netDefaultContext','\\initialized(&value->gauge32)','value->gauge32<=i']+facts
 loop='/*@\n'+'\n'.join(' loop invariant '+x+';' for x in invariants)+'\n loop assigns i,socket,value->gauge32;\n loop variant SOCKET_MAX_COUNT-i;\n*/\n   '
 return spec,loop

for file,fn in [('mibs/tcp_mib_impl.c','tcpMibGetTcpCurrEstab'),('mibs/mib2_impl_tcp.c','mib2GetTcpCurrEstab')]:
 spec,loop=contract(fn);d=w/fn;d.mkdir();view=d/'view';view.mkdir();net=view/'net.c';original=(r/'core/net.c').read_text();s=replace(original,'netGetDefaultContext','NetContext *','');assert v.verify.tokens(original)==v.verify.tokens(s);net.write_text(s)
 for source in [file,file[:-2]+'.h']:
  old=(r/source).read_text();new=replace(old,fn,'error_t ',spec)
  if source.endswith('.c'):
   pos=new.index('error_t '+fn+'(');mark=new.index('for(i = 0; i < SOCKET_MAX_COUNT; i++)',pos);new=new[:mark]+loop+new[mark:]
  assert v.verify.tokens(old)==v.verify.tokens(new)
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
 a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-wp-alias-vars','netDefaultContext','-wp-no-init-const','-wp-no-filter-init','-wp-print'];entry=d/'entry.c';body='NetContext ctx;MibVariant value;netDefaultContext=&ctx;unsigned i;\nfor(i=0;i<SOCKET_MAX_COUNT;i++){ctx.socketTable[i].type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);ctx.socketTable[i].state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);ctx.socketTable[i].localIpAddr.length=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);ctx.socketTable[i].remoteIpAddr.length=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX); }\nerror_t error='+fn+'(NULL,NULL,SIZE_MAX,&value,NULL);\n'+r'/*@ assert success: error==NO_ERROR && value.gauge32<=SOCKET_MAX_COUNT; */'+'\n'+r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n');ev=[str(entry) if x==str(unit) else x for x in a[:a.index('-then')]]+['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fn,'-rte-initialized',fn,'-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(d/'eva/properties.csv'),'-save',str(d/'eva/eva.sav')];jobs.append((fn,d,src,a,view,unit,originalunit,entry,ev))
def task(job):
 fn,d,src,a,view,unit,originalunit,entry,ev=job;extra={src,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',h,unit,originalunit,entry}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:
  try:v.command_run(ev,d/'eva',timeout=90)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['eva_error']=str(e)
  v.command_run(a,d)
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
print('Field-contract attempts complete; failures retained.')
