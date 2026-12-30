"""Prove MQTT cleanup without live resources and unsupported-protocol transport paths."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['Close','Disconnect','CloseConnection','ShutdownConnection','SaveSession'],required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],default='inlined');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClient'+args.function;wrapper=args.function in ['Close','Disconnect'];source='mqtt/mqtt_client.c' if wrapper else 'mqtt/mqtt_client_transport.c';profile=run/source.replace('/','__');target=profile/fn;proto='context->settings.transportProtocol';null=r'context==\null';non=r'context!=\null';active=non+(' && context->state!=0' if args.function=='Disconnect' else '') if wrapper else r'\true';ws='#define MQTT_CLIENT_WS_SUPPORT ENABLED' in (profile/'config/net_config.h').read_text();known=[1,2]+([3,4] if ws else []);unknown='('+' && '.join(proto+'!='+str(n) for n in known)+')'
transport=[r'\valid_read(&'+proto+r') && \initialized(&'+proto+')'];empty=[proto+r'==1 || '+proto+r'==2 ==> \valid_read(&context->socket) && \initialized(&context->socket) && context->socket==\null',proto+r'==2 ==> \valid_read(&context->tlsContext) && \initialized(&context->tlsContext) && context->tlsContext==\null']
if ws:empty+=[proto+r'==3 || '+proto+r'==4 ==> \valid_read(&context->webSocket) && \initialized(&context->webSocket) && context->webSocket==\null']
def contract(req,clauses):return '/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+clauses+'*/\n'
close_spec=contract(transport+empty,r' assigns \nothing;'+'\n')
shutdown_spec=contract(transport+[unknown],r' assigns \result \from \nothing;'+'\n'+r' ensures \result==ERROR_INVALID_PROTOCOL;'+'\n')
state_spec=contract([r'\valid(&context->state)'],r' assigns context->state \from newState,indirect:context;'+'\n'+r' ensures context->state==newState && \initialized(&context->state);'+'\n')
req=[]
if args.function=='Disconnect':req+=[non+r' ==> \valid_read(&context->state) && \initialized(&context->state)',non+' ==> context->state!=3 && context->state!=4 && context->state!=6',non+' && context->state==10 ==> '+unknown]
req+=['('+active+') ==> '+x for x in transport]
if args.function in ['Close','Disconnect','CloseConnection']:req+=['('+active+') ==> ('+x+')' for x in empty]
if wrapper:req+=['('+active+r') ==> \valid(&context->state)']
if args.function=='ShutdownConnection':req+=[unknown]
if args.function=='SaveSession':req+=[proto+'!=2']
clauses=''
if wrapper:
 clauses+=' behavior null_context:\n assumes '+null+';\n'+r' assigns \result \from indirect:context;'+'\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
 if args.function=='Disconnect':clauses+=' behavior disconnected:\n assumes '+non+' && context->state==0;\n'+r' assigns \result \from indirect:context,indirect:context->state;'+'\n'+r' ensures \result==NO_ERROR;'+'\n'
 branches=[('closing',active,'NO_ERROR')] if args.function=='Close' else [('invalid_state',active+' && context->state!=10','ERROR_NOT_CONNECTED'),('invalid_protocol',non+' && context->state==10','ERROR_INVALID_PROTOCOL')]
 for name,assume,result in branches:
  clauses+=' behavior '+name+':\n assumes '+assume+';\n'+r' assigns \result \from indirect:context'+(',indirect:context->state' if args.function=='Disconnect' else '')+(',indirect:context->settings.transportProtocol' if name=='invalid_protocol' else '')+';\n'+r' assigns context->state \from indirect:context'+(',indirect:context->state' if args.function=='Disconnect' else '')+(',indirect:context->settings.transportProtocol' if name=='invalid_protocol' else '')+';'+'\n'+r' ensures \result=='+result+';\n'+r' ensures context->state==0 && \initialized(&context->state);'+'\n'
 clauses+=' complete behaviors;\n disjoint behaviors;\n'
elif args.function=='CloseConnection':clauses+=r' assigns \nothing;'+'\n'
else:clauses+=r' assigns \result \from '+('indirect:context,indirect:context->settings.transportProtocol' if args.function=='ShutdownConnection' else r'\nothing')+';'+'\n'+r' ensures \result=='+('NO_ERROR' if args.function=='SaveSession' else 'ERROR_INVALID_PROTOCOL')+';\n'
spec=contract(req,clauses);helpers=['mqttClientCloseConnection','mqttClientChangeState']+(['mqttClientShutdownConnection'] if args.function=='Disconnect' else []) if wrapper else []
def replace_spec(s,name,replacement):
 m=re.search(r'\b(?:error_t|void) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
rels=['mqtt/'+n+ext for n in ['mqtt_client','mqtt_client_misc','mqtt_client_transport'] for ext in ['.c','.h']]
for rel in rels:
 old=(r/rel).read_text();s=old
 if re.search(r'\b(?:error_t|void) '+fn+r'\(',s):s=replace_spec(s,fn,spec)
 for h in helpers:
  if re.search(r'\b(?:error_t|void) '+h+r'\(',s):s=replace_spec(s,h,'' if args.implementation=='inlined' else {'mqttClientCloseConnection':close_spec,'mqttClientShutdownConnection':shutdown_spec,'mqttClientChangeState':state_spec}[h])
 if rel==source and args.function=='Disconnect':
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   while(!error)';assert body.count(mark)==1;loop='   /*@\n'+''.join(' loop invariant '+x+';\n' for x in req)+r' loop invariant \initialized(&error);'+'\n'+r' loop invariant error==NO_ERROR || error==ERROR_NOT_CONNECTED || error==ERROR_INVALID_PROTOCOL;'+'\n'+r' loop invariant error!=NO_ERROR ==> context->state!=0;'+'\n'+r' loop invariant error==ERROR_INVALID_PROTOCOL ==> context->state==10;'+'\n'+r' loop invariant error==ERROR_NOT_CONNECTED ==> context->state!=10;'+'\n'+r' loop assigns error;'+'\n'+r' loop variant error==NO_ERROR?1:0;'+'\n */\n';body=body.replace(mark,loop+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client','mqtt_client_misc','mqtt_client_transport']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n'+''.join('#include "'+str(view/'mqtt'/(h+'.h'))+'"\n' for h in ['mqtt_client','mqtt_client_misc','mqtt_client_transport']))
sources=[source]+(['mqtt/mqtt_client_transport.c','mqtt/mqtt_client_misc.c'] if wrapper else []);native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native)
body=''
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
def call(ctx):return ('error_t error=' if args.function!='CloseConnection' else '')+fn+'('+ctx+');\n'
if wrapper:
 body+='{MqttClientContext c;'+call('NULL')+asserts('null',['error==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state)',r'!\initialized(&c.settings.transportProtocol)'])+'}\n'
if args.function=='Disconnect':
 body+='{MqttClientContext c;c.state=0;'+call('&c')+asserts('disconnected',['error==NO_ERROR','c.state==0',r'!\initialized(&c.settings.transportProtocol)',r'!\initialized(&c.socket)',r'!\initialized(&c.tlsContext)'])+'}\n'
pranges=[(0,0),(5 if ws else 3,2147483647),(2147483648,4294967295)]+([] if args.function=='ShutdownConnection' else [(n,n) for n in known if args.function!='SaveSession' or n!=2])
sranges=[(1,2),(5,5),(7,9),(11,2147483647),(2147483648,4294967295),(10,10)] if args.function=='Disconnect' else [(None,None)]
for lo,hi in pranges:
 for sl,sh in sranges:
  if args.function=='Disconnect' and sl==10 and lo in known:continue
  tag=str(lo)+'_'+str(sl);body+='{MqttClientContext c;MqttTransportProtocol protocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.settings.transportProtocol=protocol;'
  if sl is not None:body+='MqttClientState state=(MqttClientState)Frama_C_unsigned_int_interval('+str(sl)+'U,'+str(sh)+'U);c.state=state;'
  empty_scope=args.function in ['Close','Disconnect','CloseConnection']
  if empty_scope and lo in [1,2]:body+='c.socket=NULL;'
  if empty_scope and lo==2:body+='c.tlsContext=NULL;'
  if empty_scope and ws and lo in [3,4]:body+='c.webSocket=NULL;'
  body+=call('&c');terms=['c.settings.transportProtocol==protocol',r'!\initialized(&c.settings.timeout)',r'!\initialized(&c.packet)',r'!\initialized(&c.packetLen)']
  if wrapper:terms+=['c.state==0',r'\initialized(&c.state)']
  else:terms+=[r'!\initialized(&c.state)']
  terms+=['c.socket==NULL' if empty_scope and lo in [1,2] else r'!\initialized(&c.socket)','c.tlsContext==NULL' if empty_scope and lo==2 else r'!\initialized(&c.tlsContext)']
  if ws:terms+=['c.webSocket==NULL' if empty_scope and lo in [3,4] else r'!\initialized(&c.webSocket)']
  if args.function!='CloseConnection':terms+=['error=='+('ERROR_INVALID_PROTOCOL' if args.function=='ShutdownConnection' or args.function=='Disconnect' and sl==10 else 'ERROR_NOT_CONNECTED' if args.function=='Disconnect' else 'NO_ERROR')]
  body+=asserts('case_'+tag,terms)+'}\n'
if not wrapper:
 for protocol in [0,1,2,3,4,2147483647,2147483648,4294967295]:
  if args.function=='ShutdownConnection' and protocol in known or args.function=='SaveSession' and protocol==2:continue
  body+='{static const MqttClientContext c={.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U};'+call('(MqttClientContext*)&c')+asserts('readonly_'+str(protocol),['c.settings.transportProtocol=='+str(protocol)+'U','c.state==0','c.socket==NULL','c.tlsContext==NULL']+([] if args.function=='CloseConnection' else ['error=='+('ERROR_INVALID_PROTOCOL' if args.function=='ShutdownConnection' else 'NO_ERROR')]))+'}\n'
if args.function=='Disconnect':body+='{static const MqttClientContext c={.state=0};'+call('(MqttClientContext*)&c')+asserts('readonly_zero',['error==NO_ERROR','c.state==0','c.settings.transportProtocol==0'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
for src in sources[1:]:a.insert(a.index('-then'),str(view/src))
if args.implementation=='inlined' and helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers)];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers)]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
