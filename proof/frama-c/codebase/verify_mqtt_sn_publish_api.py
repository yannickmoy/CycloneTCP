"""Investigate inactive Publish and UpdateWillMessage under their actual argument-check order."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Publish','UpdateWillMessage'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClient'+args.function;profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier';publish=args.function=='Publish';topic='topicName' if publish else 'topic'
valid=r'context!=\null && '+topic+r'!=\null && (message!=\null || length==0)'+(r' && (!dup || msgId!=\null)' if publish else '');invalid='!('+valid+')';inactive=' && '.join('context->state!='+str(n) for n in [3,4,5]);deps='indirect:context,indirect:'+topic+',indirect:message,indirect:length'+(',indirect:dup,indirect:msgId' if publish else '')
spec='/*@\n requires ('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state);'+'\n requires ('+valid+') ==> ('+inactive+');\n'
if publish:spec+=' requires ('+valid+r') && msgId!=\null ==> \valid(msgId);'+'\n requires ('+valid+r') && dup ==> \initialized(msgId);'+'\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n behavior invalid:\n assumes '+invalid+';\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
if not publish:spec+=' behavior inactive:\n assumes '+valid+';\n'+r' assigns \result \from '+deps+',indirect:context->state;\n'+r' ensures \result==ERROR_NOT_CONNECTED;'+'\n'+r' ensures context->state==\old(context->state);'+'\n'
else:
 for mode,cond in [('no_output',r'msgId==\null'),('duplicate',r'msgId!=\null && dup'),('new_output',r'msgId!=\null && !dup')]:
  spec+=' behavior '+mode+':\n assumes '+valid+';\n assumes '+cond+';\n'+r' assigns \result \from '+deps+',indirect:context->state;\n'
  if mode!='no_output':spec+=' assigns *msgId \\from '+('*msgId,' if mode=='duplicate' else '')+deps+',indirect:context->state;\n'
  spec+=r' ensures \result==ERROR_NOT_CONNECTED;'+'\n'
  if mode!='no_output':spec+=r' ensures \initialized(msgId);'+'\n ensures *msgId=='+(r'\old(*msgId)' if mode=='duplicate' else '0')+';\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
for rel in ['mqtt_sn/mqtt_sn_client.c','mqtt_sn/mqtt_sn_client.h']:
 old=(r/rel).read_text();s=old;i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2
 if s[end:i].strip():assert rel.endswith('.h');start=i
 s=s[:start]+spec+s[i:]
 if rel.endswith('.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   while(!error)';assert body.count(mark)==1
  extra_inv=(r' loop invariant \initialized(&publishMsgId);'+'\n loop invariant publishMsgId==(dup?*msgId:0);\n') if publish else '';loop='   /*@\n loop invariant '+inactive+';\n'+r' loop invariant \initialized(&error) && \initialized(&context->state);'+'\n loop invariant error==NO_ERROR || error==ERROR_NOT_CONNECTED;\n loop assigns error,time;\n loop variant error==NO_ERROR?1:0;\n */\n';body=body.replace(mark,loop+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"\n')
clock=r.parent/'Common/os_port_none.c'
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt_sn/mqtt_sn_client.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt_sn/mqtt_sn_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body='MqttSnQosLevel qos=(MqttSnQosLevel)Frama_C_unsigned_int_interval(0,4294967295U);bool_t retain=Frama_C_interval(INT_MIN,INT_MAX);\n'
def call(ctx,tp,msg,length,dup='0',out='NULL'):
 return fn+'('+','.join([ctx,tp,msg,length,'qos','retain']+([dup,out] if publish else []))+')'
for tag,ctx,tp,msg,length,dup,out in [('null','NULL','NULL','NULL','SIZE_MAX','1','NULL'),('null_context','NULL','&topicByte','&payload','SIZE_MAX','1','&id'),('null_topic','&c','NULL','&payload','SIZE_MAX','1','&id'),('null_payload','&c','&topicByte','NULL','1','1','&id')]+([('null_id','&c','&topicByte','&payload','SIZE_MAX','-1','NULL')] if publish else []):
 body+='{ MqttSnClientContext c;char topicByte,payload;uint16_t id;error_t error='+call(ctx,tp,msg,length,dup,out)+';\n/*@ assert invalid_'+tag+': error==ERROR_INVALID_PARAMETER; */\n'+r'/*@ assert untouched_'+tag+r': !\initialized(&c.state) && !\initialized(&id) && !\initialized(&topicByte) && !\initialized(&payload); */'+'\n}\n'
count=0
for lo,hi in [(0,2),(6,2147483647),(2147483648,4294967295)]:
 for dup in (['0','Frama_C_interval(INT_MIN,-1)','Frama_C_interval(1,INT_MAX)'] if publish else ['0']):
  for output in (['&id','&c.msgId']+(['NULL'] if dup=='0' else []) if publish else ['NULL']):
   for payload in ['NULL','&payload+1']:
    count+=1;tag=str(count);body+='{MqttSnClientContext c;MqttSnClientState state=(MqttSnClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.state=state;char topicByte,payload;uint16_t id;bool_t dup='+dup+';uint16_t original=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n'
    if publish and dup!='0':body+='*'+('(&id)' if output=='&id' else '(&c.msgId)')+'=original;\n'
    body+='error_t error='+call('&c','&topicByte',payload,'0' if payload=='NULL' else 'SIZE_MAX','dup',output)+';\n/*@ assert inactive_'+tag+': error==ERROR_NOT_CONNECTED; */\n/*@ assert state_'+tag+': c.state==state; */\n'
    if publish and output!='NULL':body+='/*@ assert output_'+tag+': *('+output+')=='+('0' if dup=='0' else 'original')+r' && \initialized('+output+'); */\n'
    body+=r'/*@ assert untouched_'+tag+r': !\initialized(&c.msgType) && !\initialized(&c.startTime) && !\initialized(&topicByte) && !\initialized(&payload); */'+'\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_client.c')+'"\n#include <__fc_builtin.h>\n#include <limits.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(view/'mqtt_sn/mqtt_sn_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
a[a.index('-then'):a.index('-then')]=[str(clock),'-inline-calls','osGetSystemTime','-generated-spec-mode','safe']
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn+',osGetSystemTime';ev[ev.index('-rte-initialized')+1]=fn+',osGetSystemTime';ev[ev.index('-main'):ev.index('-main')]=[str(clock),'-inline-calls','osGetSystemTime','-generated-spec-mode','safe'];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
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
