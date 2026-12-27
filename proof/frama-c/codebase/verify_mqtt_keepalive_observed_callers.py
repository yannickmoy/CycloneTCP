"""Replay the same sampled-time keep-alive candidate with eight enabled and three inactive caller cases."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],required=True);p.add_argument('--candidate',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);names=['mqttClientCheckKeepAlive'];fn=names[0];profile=run/'mqtt__mqtt_client_misc.c';target=profile/fn;helper='mqttSerializeHeader'
def formatter_spec(byte):return r'''/*@
 requires \object_pointer(&context->buffer[0]);
 requires \valid(context->buffer+(MQTT_MAX_HEADER_SIZE-2 .. MQTT_MAX_HEADER_SIZE-1));
 requires \valid(&context->packet) && \valid(&context->packetLen);
 terminates \true;
 exits \false;
 assigns context->buffer[MQTT_MAX_HEADER_SIZE-2],context->packetLen \from indirect:context;
 assigns context->buffer[MQTT_MAX_HEADER_SIZE-1] \from indirect:context;
 assigns context->packet \from context,indirect:context;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures context->packet==context->buffer+MQTT_MAX_HEADER_SIZE-2;
 ensures context->packetLen==2;
 ensures context->buffer[MQTT_MAX_HEADER_SIZE-2]=='''+str(byte)+r''' && context->buffer[MQTT_MAX_HEADER_SIZE-1]==0;
 ensures \initialized(&context->packet) && \initialized(&context->packetLen);
 ensures \initialized(context->buffer+(MQTT_MAX_HEADER_SIZE-2 .. MQTT_MAX_HEADER_SIZE-1));
*/
'''
active='(context->state==MQTT_CLIENT_STATE_IDLE || context->state==MQTT_CLIENT_STATE_PACKET_SENT)'
enabled=active+' && context->settings.keepAlive!=0'
req=[r'\valid_read(&context->state) && \initialized(&context->state)',active+r' ==> \valid_read(&context->settings.keepAlive) && \initialized(&context->settings.keepAlive)',enabled+r' ==> \valid_read(&context->keepAliveTimestamp) && \initialized(&context->keepAliveTimestamp)',enabled+r' ==> \initialized(&systemTicks)',enabled+r' ==> \object_pointer(&context->buffer[0])',enabled+r' ==> \valid(context->buffer+(3 .. 4)) && \initialized(context->buffer+(3 .. 4))']
for field in ['state','packet','packetLen','packetPos']:req.append(enabled+r' ==> \valid(&context->'+field+r') && \initialized(&context->'+field+')')
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'
spec+=' behavior inactive:\n assumes !('+enabled+');\n'+r' assigns \result \from \nothing;'+'\n'+r' ensures \result==NO_ERROR;'+'\n'
spec+=' behavior enabled:\n assumes '+enabled+';\n'+r' assigns \result \from \nothing;'+'\n'+r' assigns mqttProofKeepAliveSample \from systemTicks,indirect:context,indirect:context->state,indirect:context->settings.keepAlive;'+'\n'
ind=r'indirect:context,indirect:context->state,indirect:context->settings.keepAlive,indirect:context->keepAliveTimestamp,indirect:systemTicks'
for field in ['state','packet','packetLen','packetPos']:spec+=' assigns context->'+field+r' \from context->'+field+','+ind+(',context' if field=='packet' else '')+';\n'
spec+=r' assigns context->buffer[3 .. 4] \from context->buffer[3 .. 4],'+ind+';\n'
spec+=r' ensures \result==NO_ERROR;'+'\n'+r' ensures context->state==\old(context->state) || context->state==MQTT_CLIENT_STATE_SENDING_PACKET;'+'\n'
sent='context->state==MQTT_CLIENT_STATE_SENDING_PACKET'
spec+=' ensures '+sent+' ==> context->packet==context->buffer+3 && context->packetLen==2 && context->packetPos==0 && context->buffer[3]==192 && context->buffer[4]==0;\n'
spec+=r' ensures context->state==\old(context->state) ==> context->packet==\old(context->packet) && context->packetLen==\old(context->packetLen) && context->packetPos==\old(context->packetPos) && context->buffer[3]==\old(context->buffer[3]) && context->buffer[4]==\old(context->buffer[4]);'+'\n'
observed=r'((int32_t)(mqttProofKeepAliveSample-(uint32_t)(\old(context->keepAliveTimestamp)+\old(context->settings.keepAlive)*1000)))'
spec+=r' ensures observed_initialized: \initialized(&mqttProofKeepAliveSample);'+'\n'
spec+=' ensures observed_expired: '+observed+'>=0 ==> context->state==MQTT_CLIENT_STATE_SENDING_PACKET;\n'
spec+=' ensures observed_pending: '+observed+'<0 ==> context->state==\\old(context->state);\n'
for field in ['state','packet','packetLen','packetPos']:spec+=r' ensures \initialized(&context->'+field+');\n'
spec+=r' ensures \initialized(context->buffer+(3 .. 4));'+'\n complete behaviors;\n disjoint behaviors;\n*/\n'
clock_header=r/'proof/frama-c/models/snmp_boot_clock.h';clock=clock_header.read_text()
if args.implementation=='inlined':
 i=clock.index('systime_t osGetSystemTime(');a=clock.rfind('/*@',0,i);z=clock.index('*/',a)+2;assert not clock[z:i].strip();clock=clock[:a]+clock[i:]
assert v.verify.tokens(clock)==v.verify.tokens(clock_header.read_text());(view/'clock.h').write_text(clock)
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/name).read_text();s=old
 if 'packet.' in name:
  i=s.index('error_t mqttClientFormatPingReq(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+(formatter_spec(192) if args.implementation=='modular' else '')+s[i:]
 else:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ ghost '+('' if name.endswith('.c') else 'extern ')+'systime_t mqttProofKeepAliveSample; */\n'+spec+s[i:]
  if name.endswith('.c'):
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='         time = osGetSystemTime();';assert body.count(mark)==1;body=body.replace(mark,mark+'\n'+r'         /*@ ghost mqttProofKeepAliveSample = time; */');s=s[:f['body_start']]+body+s[f['end']:]
  if args.implementation=='inlined':
   for decl in ['error_t mqttSerializeHeader(','void mqttClientChangeState(']:
    i=s.index(decl);a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
   if name.endswith('.c'):
    i=s.index('error_t mqttSerializeHeader(');j=s.index('   for(i = 0; i < k; i++)',i);a=s.rfind('/*@',i,j);z=s.index('*/',a)+2;loop=r'''/*@
 loop invariant 0<=i<=1 && k==1 && n==MQTT_MAX_HEADER_SIZE-2;
 loop invariant remainingLen==0;
 loop invariant \initialized(&i) && \initialized(&n) && \initialized(&k) && \initialized(&remainingLen) && \initialized(&header);
 loop invariant header->type==type && header->dup==0 && header->qos==0 && header->retain==0;
 loop invariant i==0 || (header->length[0]==0 && \initialized(&header->length[0]));
 loop assigns i,remainingLen,header->length[0];
 loop variant 1-i;
 */''';s=s[:a]+loop+s[z:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 (view/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'clock.h')+'"\n#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n')
(w/'original-profile.h').write_text('#include "'+str(clock_header)+'"\n#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "mqtt/mqtt_client_misc.h"\n#include "mqtt/mqtt_client_packet.h"\n')
checks={}
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','../Common/os_port_none.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-include',str(w/'original-profile.h')];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name) if name.startswith('mqtt/') else name;a[a.index(str(w/'original-profile.h'))]=str(view/'profile.h');new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_MAX_HEADER_SIZE 5' in macros and '#define MQTT_CLIENT_BUFFER_SIZE 1024' in macros
entry=w/'entry.c';body=''
for state in ['MQTT_CLIENT_STATE_IDLE','MQTT_CLIENT_STATE_PACKET_SENT']:
 for keep in [1,65535]:
  for previous in [0,4294967295]:
   for now in [0]:
    tag=state+'_'+str(keep)+'_'+str(previous)+'_'+str(now)
    body+='{MqttClientContext c;c.packet=NULL;c.packetLen=0;c.packetPos=0;c.buffer[3]=0;c.buffer[4]=0;c.packetType=0;c.state='+state+';c.settings.keepAlive='+str(keep)+';c.keepAliveTimestamp='+str(previous)+'U;systemTicks='+str(now)+'U;error_t error='+fn+'(&c);\n'
    body+='/*@ assert status_'+tag+': error==NO_ERROR && (c.state=='+state+' || c.state==MQTT_CLIENT_STATE_SENDING_PACKET); */\n'
    body+='/*@ assert sent_'+tag+': c.state==MQTT_CLIENT_STATE_SENDING_PACKET ==> c.packet==c.buffer+3 && c.packetLen==2 && c.packetPos==0 && c.buffer[3]==192 && c.buffer[4]==0; */\n'
    body+='/*@ assert idle_'+tag+': c.state=='+state+r' ==> c.packet==\null && c.packetLen==0 && c.packetPos==0 && c.buffer[3]==0 && c.buffer[4]==0; */'+'\n'
    body+='/*@ assert sampled_'+tag+': ((int32_t)(mqttProofKeepAliveSample-(uint32_t)('+str(previous)+'U+'+str(keep)+'U*1000U))>=0) <==> c.state==MQTT_CLIENT_STATE_SENDING_PACKET; */\n'
    body+='/*@ assert frame_'+tag+': c.settings.keepAlive=='+str(keep)+' && c.keepAliveTimestamp=='+str(previous)+'U && c.packetType==0; */\n}\n'
for state in ['MQTT_CLIENT_STATE_IDLE','MQTT_CLIENT_STATE_PACKET_SENT','MQTT_CLIENT_STATE_CONNECTING']:
 body+='{MqttClientContext c;c.state='+state+';'+('' if state.endswith('CONNECTING') else 'c.settings.keepAlive=0;')+'error_t error='+fn+'(&c);\n'
 body+='/*@ assert inactive_'+state+': error==NO_ERROR && c.state=='+state+r' && !\initialized(&c.packet) && !\initialized(&c.packetLen) && !\initialized(&c.keepAliveTimestamp); */'+'\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_misc.c')]=str(view/'mqtt/mqtt_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a+=['-wp-alias-vars','systemTicks','-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
# Supply the original helper body in both modes; only actual-body mode transforms calls.
a[a.index('-then'):a.index('-then')]=[str(view/'mqtt/mqtt_client_packet.c'),str(r.parent/'Common/os_port_none.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'mqtt/mqtt_client_packet.c'),str(r.parent/'Common/os_port_none.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls',helper+',mqttClientFormatPingReq,mqttClientChangeState,osGetSystemTime'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helper+',mqttClientFormatPingReq,mqttClientChangeState,osGetSystemTime']
native_entry=w/'native-entry.c';native_entry.write_text(entry.read_text().replace('#include <__fc_builtin.h>','extern int Frama_C_interval(int min,int max);\nextern unsigned int Frama_C_unsigned_int_interval(unsigned int min,unsigned int max);'));
parent=args.candidate.resolve()
for path in view.rglob('*.[ch]'):
 old=parent/'view'/path.relative_to(view);assert path.read_text().replace(str(view),'<VIEW>')==old.read_text().replace(str(parent/'view'),'<VIEW>'),path
extra={native_entry}|set((parent/'view').rglob('*.[ch]'))|{parent/'independent/command.json',parent/'inputs-before.json'}|{w/'original-profile.h',clock_header,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 strict=shlex.split((profile/'native-command.txt').read_text());strict[-1]=str(native_entry);strict[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];v.command_run(strict,w,'strict')
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(names+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=240)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in names+[helper,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
