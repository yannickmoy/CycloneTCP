"""Check the pre-send packet type on the actual predefined-topic path, with an explicit capture transport."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Subscribe','Unsubscribe'],required=True);p.add_argument('--property',choices=['previous','expected','false'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClientSend'+args.function;source='mqtt_sn/mqtt_sn_client_message.c';profile=run/'mqtt_sn__mqtt_sn_client_message.c';target=profile/fn;requested='MQTT_SN_MSG_TYPE_'+args.function.upper()
config_profile=b/'out-mqtt-sn-identifier-baseline/mqtt_sn__mqtt_sn_client.c/config'
def match_profile(cmd):return [x.replace(str(profile/'config'),str(config_profile.resolve())) for x in cmd]
spec=r'''/*@
 requires \valid(context);
 requires \initialized(&context->predefinedTopicTable) && \initialized(&context->predefinedTopicTableSize);
 requires context->predefinedTopicTableSize==1 && \valid_read(context->predefinedTopicTable);
 requires \initialized(&context->predefinedTopicTable[0].topicName) && \initialized(&context->predefinedTopicTable[0].topicId);
 requires context->predefinedTopicTable[0].topicName==topicName;
 requires context->predefinedTopicTable[0].topicId!=MQTT_SN_INVALID_TOPIC_ID;
 requires valid_read_string(topicName) && \initialized(topicName+(0..strlen(topicName)));
 requires \initialized(&context->message.length) && context->message.length==2;
 requires \initialized(context->message.buffer+(0..1));
 requires context->message.buffer[0]==2 && context->message.buffer[1]==MQTT_SN_MSG_TYPE_PINGRESP;
 terminates \true;
 exits \false;
*/
'''
def contract(s,name,new):
 m=re.search(r'\b(?:error_t|uint16_t) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+new+s[i:]
for rel in [source,source[:-1]+'h','mqtt_sn/mqtt_sn_client_misc.c','mqtt_sn/mqtt_sn_client_misc.h','mqtt_sn/mqtt_sn_debug.c','mqtt_sn/mqtt_sn_debug.h','mqtt_sn/mqtt_sn_client_transport.h','mqtt_sn/mqtt_sn_message.h']:
 old=(r/rel).read_text();s=old
 if re.search(r'\b(?:error_t|uint16_t) '+fn+r'\(',s):s=contract(s,fn,spec)
 for helper in ['mqttSnClientFindPredefTopicName','mqttSnDumpMessage','mqttSnClientSendDatagram']:
  if re.search(r'\b(?:error_t|uint16_t) '+helper+r'\(',s) and (rel.endswith('.h') or helper!='mqttSnClientSendDatagram' and rel.endswith(('misc.c','debug.c'))):s=contract(s,helper,'')
 if rel=='mqtt_sn/mqtt_sn_message.h':
  for helper in ['mqttSnFormatSubscribe','mqttSnFormatUnsubscribe']:s=contract(s,helper,'')
 if rel=='mqtt_sn/mqtt_sn_client_misc.c':
  hf=next(x for x in inventory.definitions(s) if x['name']=='mqttSnClientFindPredefTopicName');hb=s[hf['body_start']:hf['end']];mark='loop invariant 0 <= i <= context->predefinedTopicTableSize;';assert hb.count(mark)==1;hb=hb.replace(mark,mark+'\n         loop invariant context->predefinedTopicTableSize==1 && context->predefinedTopicTable[0].topicName==topicName ==> i==0;');s=s[:hf['body_start']]+hb+s[hf['end']:]
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];marker='   //Check status code\n   if(!error)';assert body.count(marker)==1;expr=r'\false' if args.property=='false' else 'context->message.buffer[1]=='+(requested if args.property=='expected' else 'MQTT_SN_MSG_TYPE_PINGRESP');body=body.replace('   //Predefined topic ID found?', '   /*@ assert diagnostic_lookup_found: topicId!=MQTT_SN_INVALID_TOPIC_ID; */\n   //Predefined topic ID found?');body=body.replace('      //Format '+args.function.upper()+' message', '      /*@ assert diagnostic_format_unreachable: \\false; */\n      //Format '+args.function.upper()+' message');body=body.replace(marker,'   /*@ assert diagnostic_packet_type: '+expr+'; */\n'+marker);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_sn_client_message','mqtt_sn_client_misc','mqtt_sn_debug','mqtt_sn_client_transport','mqtt_sn_message']:s=s.replace('#include "mqtt_sn/'+h+'.h"','#include "'+str(view/'mqtt_sn'/(h+'.h'))+'"')
 (view/rel).write_text(s)
model=view/'capture.c';model.write_text('#include "core/net.h"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"\nsize_t proofCapturedLength;uint8_t proofCapturedType;\nerror_t mqttSnClientSendDatagram(MqttSnClientContext *context,const void *data,size_t length){proofCapturedLength=length;proofCapturedType=((const uint8_t*)data)[1];return NO_ERROR;}\n')
installed_string=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');ss=installed_string.read_text();sf=next(x for x in inventory.definitions(ss) if x['name']=='strcmp');strcmp_body=ss[sf['start']:sf['end']];strcmp_unit=view/'strcmp.c';strcmp_unit.write_text('#include <string.h>\n'+strcmp_body+'\n');v.write_json(w/'strcmp-body.json',{'source':str(installed_string),'source_sha256':v.digest(installed_string),'exact_body_tokens':True,'wp_library_contract_retained':True,'purpose':'Concrete Eva execution; not an independent proof of strcmp or native libc.'})
unit=w/'unit.c';unit.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"\n#include "'+str(strcmp_unit)+'"\n#include "'+str(model)+'"\n'+''.join('#undef TRACE_LEVEL\n#include "'+str(view/rel)+'"\n' for rel in ['mqtt_sn/mqtt_sn_client_misc.c','mqtt_sn/mqtt_sn_debug.c',source])+'#undef TRACE_LEVEL\n#include "'+str(r.parent/'Common/os_port_none.c')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a=match_profile(a);a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'target_preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest(),'transport_is_explicit_capture_model':True})
entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){MqttSnClientContext c;const char topic[]="sensor";const MqttSnPredefinedTopic table={.topicName=topic,.topicId=1};c.predefinedTopicTable=&table;c.predefinedTopicTableSize=1;c.message.length=2;c.message.buffer[0]=2;c.message.buffer[1]=MQTT_SN_MSG_TYPE_PINGRESP;MqttSnQosLevel qos=(MqttSnQosLevel)Frama_C_unsigned_int_interval(0,4294967295U);error_t error='+fn+'(&c,topic'+(',qos' if args.function=='Subscribe' else '')+');\n/*@ assert returned: error==NO_ERROR; */\n/*@ assert captured_old_packet: proofCapturedLength==2 && proofCapturedType==MQTT_SN_MSG_TYPE_PINGRESP; */\n/*@ assert metadata: c.state==MQTT_SN_CLIENT_STATE_SENDING_REQ && c.msgType=='+requested+'; */\n/*@ assert deliberately_false: \\false; */\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-prop','diagnostic_packet_type','-wp-no-filter-init','-wp-print','-wp-model','Typed','-wp-alias-vars','flags'];helpers='mqttSnClientFindPredefTopicName,mqttSnDumpMessage,mqttSnClientSendDatagram,osGetSystemTime';a[a.index('-then'):a.index('-then')]=['-inline-calls',helpers,'-generated-spec-mode','safe']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helpers,'-generated-spec-mode','safe']
a=match_profile(a);ev=match_profile(ev)
extra={config_profile/'net_config.h',installed_string,pathlib.Path(__file__),entry,unit,wp_src,eva_src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-wp-status-all','-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
