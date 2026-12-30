"""Prove early PUBLISH topic overflow with untouched context and unused parameter fields."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--buffer-size',type=int,choices=[1,6,1024],default=1024);p.add_argument('--implementation',choices=['modular','inlined'],default='inlined');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientFormatPublish';profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;helper='mqttSerializeString'
spec=r'''/*@
 requires \valid_read(&publishInfo->topicName) && \initialized(&publishInfo->topicName);
 requires \object_pointer(&context->buffer[0]);
 requires valid_read_string(publishInfo->topicName);
 requires \initialized(publishInfo->topicName+(0 .. strlen(publishInfo->topicName)));
 requires strlen(publishInfo->topicName)<=SIZE_MAX-7;
 requires strlen(publishInfo->topicName)+7>MQTT_CLIENT_BUFFER_SIZE;
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==ERROR_BUFFER_OVERFLOW;
*/
'''
for rel in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/rel).read_text();s=old
 if 'packet.' in rel:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 elif args.implementation=='inlined':
  i=s.index('error_t '+helper+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 if rel=='mqtt/mqtt_client_packet.c':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];marker='   //Failed to serialize Topic Name?';assert body.count(marker)==1;body=body.replace(marker,r'   /*@ assert serialized_overflow: error==ERROR_BUFFER_OVERFLOW; */'+'\n'+marker);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n')
checks={}
for rel in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;checks[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_MAX_HEADER_SIZE 5' in macros and '#define MQTT_CLIENT_BUFFER_SIZE '+str(args.buffer_size)+'\n' in macros
entry=w/'entry.c';body=''
lengths=[0,1,122,123,1017,1018,1024,2048] if args.buffer_size<7 else [1018,1024,2048]
for n in lengths:
 for readonly in [False,True]:
  tag=str(n)+'_'+str(int(readonly));body+='{'+('const MqttClientContext c={0};' if readonly else 'MqttClientContext c;')+'MqttPublishInfo info;info.topicName='+json.dumps('T'*n)+';error_t error='+fn+'((MqttClientContext*)&c,&info);\n'
  body+='/*@ assert error_'+tag+': error==ERROR_BUFFER_OVERFLOW; */\n'
  if readonly:body+='/*@ assert frame_'+tag+': c.packetId==0 && c.packet==\\null && c.packetLen==0 && c.buffer[0]==0 && c.payloadPos==0 && c.fragPos==0; */\n'
  else:body+='/*@ assert frame_'+tag+r': !\initialized(&c.packetId) && !\initialized(&c.packet) && !\initialized(&c.packetLen) && !\initialized(&c.buffer[0]) && !\initialized(&c.payloadPos) && !\initialized(&c.fragPos); */'+'\n'
  body+='/*@ assert unused_'+tag+r': !\initialized(&info.qos) && !\initialized(&info.dup) && !\initialized(&info.retain) && !\initialized(&info.payload) && !\initialized(&info.payloadLen) && !\initialized(&info.fragLen); */'+'\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_packet.c')]=str(view/'mqtt/mqtt_client_packet.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'mqtt/mqtt_client_misc.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'mqtt/mqtt_client_misc.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls',helper];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helper]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=240)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
