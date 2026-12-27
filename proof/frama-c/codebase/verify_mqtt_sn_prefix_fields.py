"""MQTT-SN fixed-prefix decoders with original byte-swap body, separate short and available scopes."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['Register','RegAck','PubAck'],required=True);p.add_argument('--scope',choices=['general','short'],default='general');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);(view/'common').mkdir();fn='mqttSnParse'+args.function;source='mqtt_sn/mqtt_sn_message.c';profile=run/'mqtt_sn__mqtt_sn_message.c';target=profile/fn;register=args.function=='Register';size=4 if register else 5;fit='(size_t)(message->length-message->pos)>='+str(size);short='(size_t)(message->length-message->pos)<'+str(size);out3='topicName' if register else 'returnCode';outputs=['msgId','topicId',out3];req=[r'\valid_read(message)',r'\initialized(&message->pos) && \initialized(&message->length)','message->pos<=sizeof(message->buffer)']
if args.scope=='short':req += [short]
else:
 req += [fit+' ==> message->pos+'+str(size)+'<=sizeof(message->buffer)',fit+r' ==> \initialized(message->buffer+(message->pos .. message->pos+'+str(size-1)+'))']
 req += [fit+r' ==> \valid('+x+')' for x in outputs];req += [fit+r' ==> \separated(message,'+','.join(outputs)+')']
typed='((const MqttSn'+args.function+'*)(&message->buffer[0]+message->pos))'
if args.scope=='general':
 for field in ['msgId','topicId']+([] if register else ['returnCode']):
  req += [fit+r' ==> \valid_read(&'+typed+'->'+field+r') && \initialized(&'+typed+'->'+field+')']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n';ind=r'indirect:message,indirect:message->pos,indirect:message->length'
for beh,cond,result in [('short_prefix',short,'ERROR_INVALID_LENGTH'),('available_prefix',fit,'NO_ERROR')]:
 spec+=' behavior '+beh+':\n assumes '+cond+';\n'+r' assigns \result \from '+ind+';\n'+r' ensures \result=='+result+';\n'
 if beh=='available_prefix':
  for x in outputs:
   dep='message,message->pos' if x=='topicName' else 'message->buffer[message->pos .. message->pos+'+str(size-1)+']'
   spec+=' assigns *'+x+r' \from '+dep+','+ind+',indirect:'+x+';\n'+r' ensures \initialized('+x+');\n'
  # REGISTER/REGACK/PUBACK all place topicId first and msgId second.
  spec+=r' ensures *topicId==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);'+'\n'+r' ensures *msgId==256*\old(message->buffer[message->pos+2])+\old(message->buffer[message->pos+3]);'+'\n'
  spec+=(r' ensures *topicName==(const char*)(&message->buffer[0]+\old(message->pos)+4);' if register else r' ensures *returnCode==(MqttSnReturnCode)\old(message->buffer[message->pos+4]);')+'\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
if args.scope=='general':
 for field,off in [('topicId',0),('msgId',2)]:
  old='256*'+r'\old(message->buffer[message->pos'+('' if off==0 else '+'+str(off))+'])+'+r'\old(message->buffer[message->pos+'+str(off+1)+'])'
  val=r'\old('+typed+'->'+field+')';spec=spec.replace(old,'256*('+val+'%256)+'+val+'/256')
 if register:spec=spec.replace(r'(const char*)(&message->buffer[0]+\old(message->pos)+4)',r'\old(&'+typed+'->topicName[0])')
 else:spec=spec.replace(r'(MqttSnReturnCode)\old(message->buffer[message->pos+4])',r'(MqttSnReturnCode)\old('+typed+'->returnCode)')
for rel in [source,'mqtt_sn/mqtt_sn_message.h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_message.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"');(view/rel).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();i=old.index('uint16_t swapInt16(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');(w/'native-macros.txt').write_text(subprocess.check_output(a,text=True))
def assertions(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
body=''
for pos in [0,1,1024,1025]:
 for length in range(size):
  tag=str(pos)+'_'+str(length);body+='{MqttSnMessage m;m.pos='+str(pos)+';m.length='+str(pos+length)+';error_t e='+fn+'(&m,NULL,NULL,NULL);'+assertions('short_'+tag,['e==ERROR_INVALID_LENGTH','m.pos=='+str(pos),'m.length=='+str(pos+length),r'!\initialized(&m.buffer)'])+'}\n'
body+='{static const MqttSnMessage m={.pos=1025,.length=1025};error_t e='+fn+'(&m,NULL,NULL,NULL);'+assertions('readonly',['e==ERROR_INVALID_LENGTH','m.pos==1025','m.length==1025','m.buffer[0]==0'])+'}\n'
if args.scope=='general':
 for pos in [0,1,1025-size]:
  for mode in ['exact','underflow','max']:
   if mode=='underflow' and pos==0:continue
   tag=str(pos)+'_'+mode;body+='{MqttSnMessage m;m.pos='+str(pos)+';m.length='+('0' if mode=='underflow' else 'SIZE_MAX' if mode=='max' else str(pos+size))+';'
   for i in range(size):body+='m.buffer['+str(pos+i)+']=(uint8_t)Frama_C_interval(0,255);'
   body+='uint16_t id,topic;'+('const char *name;' if register else 'MqttSnReturnCode code;')+'error_t e='+fn+'(&m,&id,&topic,'+('&name' if register else '&code')+');'
   terms=['e==NO_ERROR','topic==256*m.buffer['+str(pos)+']+m.buffer['+str(pos+1)+']','id==256*m.buffer['+str(pos+2)+']+m.buffer['+str(pos+3)+']','m.pos=='+str(pos)]
   terms += ['name==(const char*)&m.buffer['+str(pos+4)+']' if register else 'code==(MqttSnReturnCode)m.buffer['+str(pos+4)+']'];body+=assertions('available_'+tag,terms)+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(view/source)+'"\n#include "'+str(view/'common/cpu_endian.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed'];a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c'),'-inline-calls','swapInt16','-generated-spec-mode','safe']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','swapInt16','-generated-spec-mode','safe'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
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
