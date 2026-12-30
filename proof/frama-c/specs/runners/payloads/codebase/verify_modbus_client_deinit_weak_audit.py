"""Modbus client cleanup with original resource-free transport/session and volatile erasure bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--model',choices=['Typed','Region'],default='Typed');p.add_argument('--null-scope',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusClientDeinit';source='modbus/modbus_client.c';profile=run/'modbus__modbus_client.c';template=fn;target=profile/fn;helpers=['modbusClientCloseConnection','tlsFreeSessionState','cryptoZeroizeMem'];tls=r.parent/'CycloneSSL/tls/tls.c';crypto=r.parent/'CycloneCRYPTO/core/crypto_mem.c'
spec=r"""/*@
 requires context==\null || \valid(context);
 requires context!=\null ==> \initialized(&context->socket) && context->socket==\null;
 requires context!=\null ==> \initialized(&context->tlsContext) && context->tlsContext==\null;
 requires context!=\null ==> \initialized(&context->tlsSession.ticket) && context->tlsSession.ticket==\null;
 requires context!=\null ==> \initialized(&context->tlsSession.ticketAlpn) && context->tlsSession.ticketAlpn==\null;
 requires context!=\null ==> \initialized(&context->tlsSession.serverName) && context->tlsSession.serverName==\null;
 terminates \true; exits \false;
 behavior absent:
 assumes context==\null;
 assigns \nothing;
 behavior present:
 assumes context!=\null;
 assigns ((char*)context)[0 .. sizeof(ModbusClientContext)-1] \from indirect:context;
 ensures \initialized((char*)context+(0 .. sizeof(ModbusClientContext)-1));
 ensures \forall integer i; 0<=i<sizeof(ModbusClientContext) ==> ((char*)context)[i]==0;
 complete behaviors; disjoint behaviors;
*/
"""
if args.null_scope:spec=r'''/*@ requires context==\null; terminates \true; exits \false; assigns \nothing; */'''+'\n'
for rel in [source,source[:-1]+'h','modbus/modbus_client_transport.h']:
 old=(r/rel).read_text();s=old
 name='modbusClientCloseConnection' if rel.endswith('_transport.h') else fn
 i=s.index('void '+name+'(');aa=s.rfind('/*@',0,i);z=s.index('*/',aa)+2;contract='/* Actual body is analyzed. */\n' if name!=fn else spec
 s=s[:aa]+contract+s[i:] if not s[z:i].strip() else s[:i]+contract+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus/modbus_client.h','modbus/modbus_client_transport.h']:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/rel).write_text(s)

profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(view/'modbus/modbus_client.h')+'"\n#if MODBUS_CLIENT_TLS_SUPPORT != ENABLED || TLS_MAX_VERSION < TLS_VERSION_1_3 || TLS_SNI_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED || !defined(_OS_PORT_NONE_H)\n#error Recorded TLS/SNI/TLS1.3 enabled no-RTOS profile required\n#endif\n')
parts=[]
for src,name in [(r/'modbus/modbus_client_transport.c','modbusClientCloseConnection'),(tls,'tlsFreeSessionState')]:
 text=src.read_text();f=next(x for x in inventory.definitions(text) if x['name']==name);parts.append(text[f['start']:f['end']])
helperunit=view/'actual_helpers.c';helperunit.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "'+str(view/'modbus/modbus_client_transport.h')+'"\n#include "debug.h"\n'+'\n'.join(parts)+'\n')
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helperunit)+'"\n#include "'+str(view/source)+'"\n#include "'+str(crypto)+'"\n')

an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(crypto) if name=='cryptoZeroizeMem' else str(tls) if name=='tlsFreeSessionState' else 'modbus/modbus_client_transport.c' if name=='modbusClientCloseConnection' else source;separate=subprocess.check_output(an,text=True)
 if name=='cryptoZeroizeMem':
  pat=r'__attribute__\(\(weak\)\) void cryptoZeroizeMem\([^}]+\}'
  assert v.verify.tokens(re.search(pat,joined)[0])==v.verify.tokens(re.search(pat,separate)[0])
 else:
  f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']])
 audit.append(name)

v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'tls13_enabled':True,'sni_enabled':True,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=fn+'(NULL);'+ass('null',['1==1'])+'\n'
setup='c.socket=NULL;c.tlsContext=NULL;c.tlsSession.ticket=NULL;c.tlsSession.ticketAlpn=NULL;c.tlsSession.serverName=NULL;'
body+='{ModbusClientContext c;'+setup+fn+'(&c);'+ass('partial',[r'\initialized(&c)',r'\forall integer i; 0<=i<sizeof(c) ==> ((char*)&c)[i]==0','c.socket==NULL && c.state==0 && c.tlsContext==NULL'])+'}\n'
body+='{struct {unsigned before;ModbusClientContext c;unsigned after;} s;s.before=Frama_C_unsigned_int_interval(0,4294967295U);s.after=Frama_C_unsigned_int_interval(0,4294967295U);unsigned before=s.before,after=s.after;'+setup.replace('c.','s.c.')+fn+'(&s.c);'+ass('embedded',['s.before==before && s.after==after',r'\initialized(&s.c)',r'\forall integer i; 0<=i<sizeof(s.c) ==> ((char*)&s.c)[i]==0','s.c.socket==NULL && s.c.tlsContext==NULL'])+'}\n'
if args.null_scope:body=fn+'(NULL);'+ass('null',['1==1'])+'\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model',args.model]
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
