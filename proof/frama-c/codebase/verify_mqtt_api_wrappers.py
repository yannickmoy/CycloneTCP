"""Check invalid/inactive MQTT Publish, Task and ProcessEvents with modular or actual callees."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['Publish','Task','ProcessEvents'],required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--publish-candidate',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClient'+args.function;source='mqtt/mqtt_client_misc.c' if args.function=='ProcessEvents' else 'mqtt/mqtt_client.c';profile=run/source.replace('/','__');target=profile/fn;pub=args.publish_candidate.resolve()
inactive=' && '.join('context->state!='+str(n) for n in ([3,4,5,6,8,9] if args.function=='Publish' else [3,4,6,8]))
valid=r'context!=\null && topic!=\null && (message!=\null || length==0)' if args.function=='Publish' else (r'context!=\null' if args.function=='Task' else r'\true')
req=['('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state)','('+valid+') ==> ('+inactive+')']
if args.function=='Publish':
 req[:0]=[r'context!=\null && topic!=\null ==> \object_pointer(topic)',r'context!=\null && topic!=\null && message!=\null ==> \object_pointer((const char*)message)']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'
if args.function=='Publish':
 bs=[('null_args',r'context==\null || topic==\null','indirect:context,indirect:topic',True),('null_payload',r'context!=\null && topic!=\null && message==\null && length!=0','indirect:context,indirect:topic,indirect:message,indirect:length',True),('inactive_pointer',r'context!=\null && topic!=\null && message!=\null','indirect:context,indirect:topic,indirect:message,indirect:context->state',False),('inactive_empty',r'context!=\null && topic!=\null && message==\null && length==0','indirect:context,indirect:topic,indirect:message,indirect:length,indirect:context->state',False)]
else:bs=([('null_context',r'context==\null','indirect:context',True)] if args.function=='Task' else [])+[('inactive',valid,'indirect:context' if args.function=='Task' else r'\nothing',False)]
for name,assume,deps,invalid in bs:
 spec+=' behavior '+name+':\n assumes '+assume+';\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result=='+('ERROR_INVALID_PARAMETER' if invalid else 'ERROR_NOT_CONNECTED' if args.function=='Publish' else 'NO_ERROR')+';\n'
 if not invalid:spec+=r' ensures context->state==\old(context->state);'+'\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
helpers=['mqttClientPublishEx'] if args.function=='Publish' else ['mqttClientCheckKeepAlive']+(['mqttClientProcessEvents'] if args.function=='Task' else [])
keep=r'''/*@
 requires \valid_read(&context->state) && \initialized(&context->state);
 requires context->state!=3 && context->state!=6;
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures context->state==\old(context->state);
*/
'''
proc=r'''/*@
 requires \valid_read(&context->state) && \initialized(&context->state);
 requires context->state!=3 && context->state!=4 && context->state!=6 && context->state!=8;
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures context->state==\old(context->state);
*/
'''
def replace_spec(s,name,replacement):
 i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
rels=['mqtt/mqtt_client.c','mqtt/mqtt_client.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']
for rel in rels:
 old=(r/rel).read_text();s=(pub/'view'/rel).read_text().replace(str(pub/'view')+'/','') if args.function=='Publish' and 'misc' not in rel else old
 if rel==source or rel==source[:-1]+'h':s=replace_spec(s,fn,spec)
 for h in helpers:
  if 'error_t '+h+'(' in s:
   hs='' if args.implementation=='inlined' else (keep if h=='mqttClientCheckKeepAlive' else proc if h=='mqttClientProcessEvents' else None)
   if hs is not None:s=replace_spec(s,h,hs)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client','mqtt_client_misc']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt/mqtt_client.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n')
sources=[source]+(['mqtt/mqtt_client_misc.c'] if args.function=='Task' else []);native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native)
body='char topic,fragment;uint16_t packetId=0x5aa5;\nMqttQosLevel qos=(MqttQosLevel)Frama_C_unsigned_int_interval(0,4294967295U);bool_t retain=Frama_C_interval(-2147483647-1,2147483647);size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,18446744073709551615ULL);systime_t timeout=Frama_C_unsigned_int_interval(0,4294967295U);\n'
def call(ctx,topic='&topic',message='&fragment',length='length',packet='&packetId'):
 return fn+'('+ctx+(','+topic+','+message+','+length+',qos,retain,'+packet if args.function=='Publish' else ',timeout')+')'
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
if args.function!='ProcessEvents':
 cases=[('null','NULL','NULL','NULL','length')]
 if args.function=='Publish':cases+=[('null_context','NULL','&topic','&fragment','length'),('null_topic','&c','NULL','&fragment','length'),('null_payload','&c','&topic','NULL','1'),('null_payload_max','&c','&topic','NULL','SIZE_MAX')]
 for tag,ctx,tp,msg,ln in cases:
  body+='{MqttClientContext c;error_t error='+call(ctx,tp,msg,ln)+';\n'+asserts('invalid_'+tag,['error==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state)',r'!\initialized(&c.settings.timeout)','packetId==0x5aa5'])+'}\n'
ranges=[(0,2),(7,7),(10,2147483647),(2147483648,4294967295)] if args.function=='Publish' else [(0,2),(5,5),(7,7),(9,2147483647),(2147483648,4294967295)]
for lo,hi in ranges:
 for empty in ([False,True] if args.function=='Publish' else [False]):
  tag=str(lo)+'_'+str(int(empty));body+='{MqttClientState state=(MqttClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);MqttClientContext c;c.state=state;error_t error='+call('&c',message='NULL' if empty else '&fragment',length='0' if empty else 'length')+';\n'
  body+=asserts('inactive_'+tag,['error=='+('ERROR_NOT_CONNECTED' if args.function=='Publish' else 'NO_ERROR'),'c.state==state','packetId==0x5aa5']+[r'!\initialized(&'+x+')' for x in ['c.settings.keepAlive','c.keepAliveTimestamp','c.packet','c.packetPos','c.settings.timeout','topic','fragment']])+'}\n'
for state in ([0,1,2,7,10,2147483647,4294967295] if args.function=='Publish' else [0,1,2,5,7,9,10,2147483647,4294967295]):
 body+='{static const MqttClientContext c={.state=(MqttClientState)'+str(state)+'U};static const uint16_t untouched=0x5aa5;error_t error='+call('(MqttClientContext*)&c',packet='(uint16_t*)&untouched')+';\n'+asserts('readonly_'+str(state),['error=='+('ERROR_NOT_CONNECTED' if args.function=='Publish' else 'NO_ERROR'),'c.state=='+str(state)+'U','untouched==0x5aa5'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if args.function=='Task':a.insert(a.index('-then'),str(view/'mqtt/mqtt_client_misc.c'))
if args.implementation=='inlined':
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers)];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers)]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),pub/'inputs-before.json'}|set((pub/'view').rglob('*.[ch]'))|{pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
