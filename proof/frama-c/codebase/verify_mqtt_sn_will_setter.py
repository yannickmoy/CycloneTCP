"""MQTT-SN Will setter: partial error writes, ordered aliases and flag-bitfield boundary."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['general','early','payload-error'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClientSetWillMessage';profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/fn
N=r'context!=\null && topic!=\null';T=N+' && strlen(topic)<=MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN';S=T+r' && (length==0 || (message!=\null && length<=MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN))';P=T+r' && 0<length<=MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN && message!=\null';W='context->willMessage'
req=[(N,'valid_read_string(topic)'),(N,r'\initialized(topic+(0 .. strlen(topic)))'),(T,r'\valid('+W+'.topic+(0 .. strlen(topic)))'),(T,r'\separated('+W+'.topic+(0 .. strlen(topic)),topic+(0 .. strlen(topic)))'),(S,r'\valid(&'+W+'.length)'),(S,r'\valid(&'+W+'.flags)'),(S,r'\initialized(&'+W+'.flags.all)'),(P,r'valid_read_or_empty((char*)message,length)'),(P,r'\initialized((char*)message+(0 .. length-1))'),(P,r'valid_or_empty(&'+W+'.payload[0],length)'),(P,r'\separated('+W+'.payload+(0 .. length-1),(char*)message+(0 .. length-1))')]
spec='/*@\n'+''.join(' requires '+cond+' ==> '+prop+';\n' for cond,prop in req)
if args.scope=='early':spec+=r' requires context==\null || topic==\null || strlen(topic)>MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN;'+'\n'
if args.scope=='payload-error':spec+=' requires '+T+r' && length>0 && (message==\null || length>MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN);'+'\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n';ind=r'indirect:context,indirect:topic';read=ind+r',indirect:topic[0 .. strlen(topic)]';branch=read+r',indirect:message,indirect:length';topicpost=[r'strlen(&'+W+r'.topic[0])==\old(strlen(topic))',r'\initialized('+W+r'.topic+(0 .. \old(strlen(topic))))',r'\forall integer k;0<=k<=\old(strlen(topic)) ==> '+W+r'.topic[k]==\old(topic[k])']
for name,assumes,result,copied,success,payload in [('null_parameter',r'context==\null || topic==\null','ERROR_INVALID_PARAMETER',False,False,False),('topic_long',N+' && strlen(topic)>MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN','ERROR_INVALID_LENGTH',False,False,False),('payload_null',T+r' && length>0 && message==\null','ERROR_INVALID_PARAMETER',True,False,False),('payload_long',T+r' && message!=\null && length>MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN','ERROR_INVALID_LENGTH',True,False,False),('zero_payload',T+' && length==0','NO_ERROR',True,True,False),('copied_payload',P,'NO_ERROR',True,True,True)]:
 spec+=' behavior '+name+':\n  assumes '+assumes+';\n';deps=ind if name=='null_parameter' else read if name=='topic_long' else branch;spec+=r'  assigns \result \from '+deps+';\n'
 if copied:spec+='  assigns '+W+r'.topic[0 .. strlen(topic)] \from topic[0 .. strlen(topic)],'+read+';\n'
 if success:spec+='  assigns '+W+r'.length \from length,'+branch+';\n  assigns '+W+r'.flags \from '+W+'.flags,qos,retain,'+branch+';\n'
 if payload:spec+='  assigns '+W+r'.payload[0 .. length-1] \from ((char*)message)[0 .. length-1],topic[0 .. strlen(topic)],'+branch+';\n'
 spec+=r'  ensures \result=='+result+';\n'
 if copied:spec+=''.join('  ensures '+x+';\n' for x in topicpost)
 if success:
  spec+='  ensures '+W+'.length==length;\n  ensures '+r'\initialized(&'+W+'.length);\n  ensures '+r'\initialized(&'+W+'.flags.all);\n  ensures '+W+'.flags.qos==((uint8_t)qos)%4 && '+W+'.flags.retain==((uint8_t)retain)%2;\n  ensures '+W+r'.flags.all==((\old('+W+'.flags.all)&143) | ((((uint8_t)qos)%4)*32) | ((((uint8_t)retain)%2)*16));\n'
 if payload:
  spec+=r'  ensures \initialized('+W+'.payload+(0 .. length-1));\n'
  spec+=r'  ensures \forall integer k;0<=k<length && \separated((char*)message+k,'+W+r'.topic+(0 .. \old(strlen(topic)))) ==> ((char*)'+W+r'.payload)[k]==\old(((char*)message)[k]);'+'\n'
  spec+=r'  ensures \forall integer k,j;0<=k<length && 0<=j<=\old(strlen(topic)) && (char*)message+k==&'+W+r'.topic[j] ==> ((char*)'+W+r'.payload)[k]==\old(topic[j]);'+'\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
for file in ['mqtt_sn/mqtt_sn_client.c','mqtt_sn/mqtt_sn_client.h']:
 old=(r/file).read_text();s=old;i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"');(view/file).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt_sn/mqtt_sn_client.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt_sn/mqtt_sn_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_SN_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN 32' in macros and '#define MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN 32' in macros
entry=w/'entry.c';body=''
if args.scope=='general':cases=[(n,32-n,False) for n in range(33)]+[(0,0,True),(32,0,True),(32,32,False),(0,33,False),(32,18446744073709551615,False),(0,1,True),(32,18446744073709551615,True),(33,0,True),(64,18446744073709551615,False)]
elif args.scope=='early':cases=[(33,0,True),(64,18446744073709551615,False)]
else:cases=[(n,m,null) for n in [0,1,16,32] for m,null in [(1,True),(18446744073709551615,True),(33,False),(18446744073709551615,False)]]
for index,(n,m,null) in enumerate(cases):
 result='ERROR_INVALID_LENGTH' if n>32 else 'ERROR_INVALID_PARAMETER' if m>0 and null else 'ERROR_INVALID_LENGTH' if m>32 else 'NO_ERROR';body+='{ MqttSnClientContext context; char topic[]='+json.dumps('T'*n)+';char message[32]={' + ','.join(str(i) for i in range(1,33))+'};\n';init_flags=result=='NO_ERROR'
 if init_flags:body+='uint8_t oldFlags=Frama_C_unsigned_int_interval(0,255);context.willMessage.flags.all=oldFlags;MqttSnQosLevel qos=(MqttSnQosLevel)Frama_C_unsigned_int_interval(0,UINT32_MAX);bool_t retain=Frama_C_interval(INT_MIN,INT_MAX);'
 body+='error_t error='+fn+'(&context,topic,'+('NULL' if null else 'message')+','+str(m)+'ULL,'+('qos,retain' if init_flags else 'MQTT_SN_QOS_LEVEL_2,7')+');\n';body+='/*@ assert result_'+str(index)+': error=='+result+'; */\n'
 if n<=32:
  body+='/*@ assert topic_'+str(index)+': '+' && '.join('context.willMessage.topic['+str(k)+']=='+str(84 if k<n else 0) for k in range(n+1))+'; */\n';body+='/*@ assert topic_init_'+str(index)+r': \initialized(context.willMessage.topic+(0 .. '+str(n)+')); */\n'
 if init_flags:
  body+='/*@ assert metadata_'+str(index)+': context.willMessage.length=='+str(m)+' && context.willMessage.flags.qos==((uint8_t)qos)%4 && context.willMessage.flags.retain==((uint8_t)retain)%2; */\n';body+='/*@ assert flag_byte_'+str(index)+': context.willMessage.flags.all==((oldFlags&143)|((((uint8_t)qos)%4)*32)|((((uint8_t)retain)%2)*16)); */\n'
  if m:body+='/*@ assert payload_'+str(index)+': '+' && '.join('context.willMessage.payload['+str(k)+']=='+str(k+1) for k in range(m))+'; */\n'
 else:body+='/*@ assert unchanged_length_'+str(index)+r': !\initialized(&context.willMessage.length); */'+'\n'
 body+='}\n'
if args.scope!='payload-error':
 for mask in range(3):body+='{MqttSnClientContext context;char topic=84;error_t error='+fn+'('+('&context' if mask&1 else 'NULL')+','+('&topic' if mask&2 else 'NULL')+',NULL,18446744073709551615ULL,MQTT_SN_QOS_LEVEL_0,0);\n/*@ assert null_'+str(mask)+': error==ERROR_INVALID_PARAMETER; */}\n'
if args.scope=='general':
 body+=r'''{
 MqttSnClientContext context;char topic[]="NEW";context.willMessage.flags.all=0x8F;
 context.willMessage.topic[0]='O';context.willMessage.topic[1]='L';context.willMessage.topic[2]='D';context.willMessage.topic[3]=0;
 error_t error=mqttSnClientSetWillMessage(&context,topic,context.willMessage.topic,4,MQTT_SN_QOS_LEVEL_1,1);
 /*@ assert changed_source_alias: error==NO_ERROR && context.willMessage.payload[0]=='N' && context.willMessage.payload[1]=='E' && context.willMessage.payload[2]=='W' && context.willMessage.payload[3]==0; */
 }
 {
 MqttSnClientContext context;char message[]="NEW";context.willMessage.flags.all=0x8F;
 context.willMessage.payload[0]='O';context.willMessage.payload[1]='L';context.willMessage.payload[2]='D';context.willMessage.payload[3]=0;
 error_t error=mqttSnClientSetWillMessage(&context,(char*)context.willMessage.payload,message,4,MQTT_SN_QOS_LEVEL_1,1);
 /*@ assert consumed_source_alias: error==NO_ERROR && context.willMessage.topic[0]=='O' && context.willMessage.topic[1]=='L' && context.willMessage.topic[2]=='D' && context.willMessage.topic[3]==0 && context.willMessage.payload[0]=='N'; */
 }
'''
body+=r' /*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_client.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(view/'mqtt_sn/mqtt_sn_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if '-wp-model' in ev:
 i=ev.index('-wp-model');del ev[i:i+2]
assert a.count('-wp-model')==1
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
