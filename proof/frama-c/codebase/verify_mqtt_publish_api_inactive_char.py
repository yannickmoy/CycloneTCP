"""Prove staged parameter rejection and inactive PublishEx states without initializing unused fields."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['PublishEx'],default='PublishEx');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClient'+args.function;profile=run/'mqtt__mqtt_client.c';target=profile/'mqttClientPublishEx'
base=r'context!=\null && publishInfo!=\null';topic=base+r' && publishInfo->topicName!=\null';valid='('+topic+r') && (publishInfo->payload!=\null || publishInfo->payloadLen==0)';inactive=' && '.join('context->state!='+str(n) for n in [3,4,5,6,8,9]);req=[ '('+base+r') ==> \valid_read(&publishInfo->topicName) && \initialized(&publishInfo->topicName)', '('+topic+r') ==> \valid_read(&publishInfo->payload) && \initialized(&publishInfo->payload)', '('+topic+r' && publishInfo->payload==\null) ==> \valid_read(&publishInfo->payloadLen) && \initialized(&publishInfo->payloadLen)', '('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state)', '('+valid+') ==> ('+inactive+')']
req.insert(1,'('+base+r') ==> publishInfo->topicName==\null || \object_pointer(publishInfo->topicName)');req.insert(3,'('+topic+r') ==> publishInfo->payload==\null || \object_pointer((const char*)publishInfo->payload)');
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'
deps='indirect:context,indirect:publishInfo';td=deps+',indirect:publishInfo->topicName';pd=td+',indirect:publishInfo->payload';ld=pd+',indirect:publishInfo->payloadLen'
for name,assume,fr,invalid in [('null_args',r'context==\null || publishInfo==\null',deps,True),('null_topic',base+r' && publishInfo->topicName==\null',td,True),('null_payload',topic+r' && publishInfo->payload==\null && publishInfo->payloadLen!=0',ld,True),('inactive_pointer',topic+r' && publishInfo->payload!=\null',pd+',indirect:context->state',False),('inactive_empty',topic+r' && publishInfo->payload==\null && publishInfo->payloadLen==0',ld+',indirect:context->state',False)]:
 spec+=' behavior '+name+':\n assumes '+assume+';\n'+r' assigns \result \from '+fr+';\n'+r' ensures \result=='+('ERROR_INVALID_PARAMETER' if invalid else 'ERROR_NOT_CONNECTED')+';\n'
 if not invalid:spec+=r' ensures context->state==\old(context->state);'+'\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
for rel in ['mqtt/mqtt_client.c','mqtt/mqtt_client.h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel.endswith('.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   while(!error)';assert body.count(mark)==1
  loop='   /*@\n loop invariant '+inactive+';\n'+r' loop invariant \initialized(&error) && \initialized(&context->state);'+'\n loop invariant error==NO_ERROR || error==ERROR_NOT_CONNECTED;\n loop assigns error;\n loop variant error==NO_ERROR?1:0;\n */\n';body=body.replace(mark,loop+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt/mqtt_client.h"','#include "'+str(view/'mqtt/mqtt_client.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt/mqtt_client.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/'mqtt/mqtt_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body='char topic,fragment;\n'
cases=[('null','NULL','NULL',''),('null_context','NULL','&p',''),('null_info','&c','NULL',''),('null_topic','&c','&p','p.topicName=NULL;'),('null_payload','&c','&p','p.topicName=&topic;p.payload=NULL;p.payloadLen=1;'),('null_payload_max','&c','&p','p.topicName=&topic;p.payload=NULL;p.payloadLen=SIZE_MAX;')]
for tag,ctx,info,setup in cases:
 body+='{MqttClientContext c;MqttPublishInfo p;'+setup+'error_t error='+fn+'('+ctx+','+info+');\n'
 body+='/*@ assert invalid_'+tag+r': error==ERROR_INVALID_PARAMETER && !\initialized(&c.state) && !\initialized(&c.packetType) && !\initialized(&p.qos) && !\initialized(&p.fragLen) && !\initialized(&topic) && !\initialized(&fragment); */'+'\n}\n'
for low,high in [(0,2),(7,7),(10,2147483647),(2147483648,4294967295)]:
 for empty in [False,True]:
  tag=str(low)+'_'+str(int(empty));body+='{MqttClientState state=(MqttClientState)Frama_C_unsigned_int_interval('+str(low)+'U,'+str(high)+'U);MqttClientContext c;MqttPublishInfo p;c.state=state;p.topicName=&topic;'+('p.payload=NULL;p.payloadLen=0;' if empty else 'p.payload=&fragment;')+'error_t error='+fn+'(&c,&p);\n'
  body+='/*@ assert inactive_'+tag+r': error==ERROR_NOT_CONNECTED && c.state==state && !\initialized(&c.packetType) && !\initialized(&c.settings.timeout) && !\initialized(&p.qos) && !\initialized(&p.fragLen) && !\initialized(&p.packetId)'+('' if empty else r' && !\initialized(&p.payloadLen)')+r' && !\initialized(&topic) && !\initialized(&fragment); */'+'\n}\n'
for state in [0,1,2,7,10,2147483647,4294967295]:
 body+='{static const MqttClientContext c={.state=(MqttClientState)'+str(state)+'U};const MqttPublishInfo p={.topicName=&topic,.payload=&fragment};error_t error='+fn+'((MqttClientContext*)&c,(MqttPublishInfo*)&p);\n/*@ assert readonly_'+str(state)+': error==ERROR_NOT_CONNECTED && c.state=='+str(state)+'U && p.topicName==&topic && p.payload==&fragment; */}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client.c')]=str(view/'mqtt/mqtt_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttClientPublishEx/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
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
