"""Modbus connection entry scopes, retaining TLS and actual resource-free close helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Connect','Disconnect','Close','ShutdownConnection','CloseConnection'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);kind=args.function;fn='modbusClient'+kind;transport=kind.endswith('Connection');source='modbus/modbus_client'+('_transport' if transport else '')+'.c';profile=run/source.replace('/','__');template='modbusClientShutdownConnection' if transport else 'modbusClientConnect';target=profile/template;void=kind=='CloseConnection';loop=kind in ['Connect','Disconnect'];stable=2 if kind=='Connect' else 0;valid=r'context!=\null'+(r' && serverIpAddr!=\null' if kind=='Connect' else '');invalid='!('+valid+')';wrong='('+valid+')'+(' && context->state!='+str(stable) if loop else '');inactive='context->state!=0 && context->state!=1' if kind=='Connect' else 'context->state!=2 && context->state!=6';helpers=['modbusClientCloseConnection'] if not transport else []
resource=r'\valid_read(&context->socket) && \initialized(&context->socket) && context->socket==\null && \valid_read(&context->tlsContext) && \initialized(&context->tlsContext) && context->tlsContext==\null';deps='indirect:context'+(',indirect:serverIpAddr' if kind=='Connect' else '');resdeps=deps+',indirect:context->socket,indirect:context->tlsContext'
spec='/*@\n'
if loop:spec+=' requires ('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state);'+'\n requires ('+valid+') ==> ('+inactive+');\n'
spec+=' requires '+('' if transport else '('+wrong+') ==> ')+'('+resource+');\n'
if not transport:spec+=' requires ('+wrong+r') ==> \valid(&context->state);'+'\n'
spec+=r' terminates \true; exits \false;'+'\n'
if not transport:
 spec+=' behavior invalid:\n assumes '+invalid+';\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
 if loop:spec+=' behavior already_done:\n assumes '+valid+' && context->state=='+str(stable)+';\n'+r' assigns \result \from '+deps+',indirect:context->state;\n'+r' ensures \result==NO_ERROR;'+'\n'
 spec+=' behavior '+('wrong_state' if loop else 'closed')+':\n assumes '+wrong+';\n'+r' assigns \result,context->state \from '+resdeps+(',indirect:context->state' if loop else '')+';\n'+r' ensures \result=='+('ERROR_WRONG_STATE' if loop else 'NO_ERROR')+';\n ensures context->state==0;\n'+r' ensures \initialized(&context->state);'+'\n complete behaviors; disjoint behaviors;\n'
else:spec+=(r' assigns \nothing;' if void else r' assigns \result \from '+resdeps+';\n'+r' ensures \result==NO_ERROR;')+'\n'
spec+='*/\n'
def change(s,name,contract):
 i=s.index(('void ' if name=='modbusClientCloseConnection' else 'error_t ')+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;a=i if s[z:i].strip() else a;return s[:a]+contract+s[i:]
rels=set([source,source[:-1]+'h','modbus/modbus_client.h','modbus/modbus_client_transport.h'])
if helpers:rels.add('modbus/modbus_client_transport.c')
for rel in sorted(rels):
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:s=change(s,fn,spec)
 for h in helpers:
  if rel in ['modbus/modbus_client_transport.c','modbus/modbus_client_transport.h']:s=change(s,h,'/* Actual helper body is analyzed. */\n')
 if rel==source and loop:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   while(!error)';assert body.count(mark)==1;inv='   /*@\n loop invariant '+inactive+';\n'+r' loop invariant context->state==\at(context->state,Pre);'+'\n'+r' loop invariant \initialized(&error) && \initialized(&context->state);'+'\n loop invariant error==NO_ERROR || error==ERROR_WRONG_STATE;\n loop invariant context->state=='+str(stable)+' ==> error==NO_ERROR;\n loop assigns error;\n loop variant error==NO_ERROR?1:0;\n */\n';body=body.replace(mark,inv+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_client','modbus_client_transport']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(view/'modbus/modbus_client.h')+'"\n#include "'+str(view/'modbus/modbus_client_transport.h')+'"\n#if MODBUS_CLIENT_TLS_SUPPORT != ENABLED\n#error Recorded TLS-enabled profile required\n#endif\n')
unit=w/'unit.c';parts=[]
for h in helpers:
 s=(view/'modbus/modbus_client_transport.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==h);parts.append(s[f['start']:f['end']])
helper=view/'helpers.c';helper.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(parts)+'\n');unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;a[-1]=str(unit);joined=subprocess.check_output(a,text=True);audit=[]
for name in helpers+[fn]:
 a[-1]='modbus/modbus_client_transport.c' if name in helpers else source;separate=subprocess.check_output(a,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'scope':'entry paths exclude live resources and connection progress'})
def call(ctx,addr='&addr'):return fn+'('+ctx+(','+addr+',port' if kind=='Connect' else '')+')'
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n' if kind=='Connect' else ''
if not transport:
 for ctx,addr,tag in [('NULL','NULL','null')]+([('NULL','&addr','null_context'),('&c','NULL','null_address')] if kind=='Connect' else []):
  body+='{ModbusClientContext c;IpAddr addr;error_t e='+call(ctx,addr)+';\n'+ass(tag,['e==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state) && !\initialized(&addr)'])+'}\n'
if loop:
 body+='{ModbusClientContext c;IpAddr addr;c.state=(ModbusClientState)'+str(stable)+';error_t e='+call('&c')+';\n'+ass('stable',['e==NO_ERROR',r'!\initialized(&c.socket) && !\initialized(&c.tlsContext) && !\initialized(&c.timestamp) && !\initialized(&addr)'])+'}\n'
 body+='{static const ModbusClientContext c={.state=(ModbusClientState)'+str(stable)+'};IpAddr addr;error_t e='+call('(ModbusClientContext*)&c')+';\n'+ass('readonly',['e==NO_ERROR'])+'}\n'
 intervals=[(3,2147483647),(2147483648,4294967295)] if kind=='Connect' else [(1,1),(3,5),(7,2147483647),(2147483648,4294967295)]
 for lo,hi in intervals:
  body+='{ModbusClientContext c;IpAddr addr;c.state=(ModbusClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.socket=NULL;c.tlsContext=NULL;error_t e='+call('&c')+';\n'+ass('wrong_'+str(lo),['e==ERROR_WRONG_STATE','c.state==0','c.socket==NULL && c.tlsContext==NULL',r'!\initialized(&c.timestamp) && !\initialized(&c.timeout) && !\initialized(&addr)'])+'}\n'
else:
 for read in ([False,True] if transport else [False]):
  body+='{' + ('static const ModbusClientContext c={.socket=NULL,.tlsContext=NULL};' if read else 'ModbusClientContext c;c.socket=NULL;c.tlsContext=NULL;')
  body+=('' if void else 'error_t e=')+call('(ModbusClientContext*)&c' if read else '&c')+';\n'+ass('call_'+str(int(read)),([] if void else ['e==NO_ERROR'])+['c.socket==NULL && c.tlsContext==NULL']+([] if read else [r'!\initialized(&c.timestamp) && !\initialized(&c.timeout)',r'!\initialized(&c.state)' if transport else 'c.state==0 && \\initialized(&c.state)']))+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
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
