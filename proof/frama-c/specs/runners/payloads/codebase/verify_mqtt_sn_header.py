"""MQTT-SN header decoding and short-header rejection with actual byte-swap implementation."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--scope',choices=['general','short'],default='general');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);(view/'common').mkdir();fn='mqttSnParseHeader';source='mqtt_sn/mqtt_sn_message.c';profile=run/'mqtt_sn__mqtt_sn_message.c';target=profile/fn
length='message->length';byte='message->buffer';ext=byte+'[0]==1';wire='(256*'+byte+'[1]+'+byte+'[2])';good='('+length+'>0 && (('+ext+' && '+length+'>=4 && '+wire+'>=4 && '+wire+'<='+length+') || ('+byte+'[0]!=1 && '+length+'>=2 && '+byte+'[0]>=2 && '+byte+'[0]<='+length+')))';req=[r'\valid_read(message)',r'\initialized(&message->length)',length+r'>0 ==> \initialized(&message->buffer[0])']
if args.scope=='short':req += [length+'==0 || '+length+'<('+ext+'?4:2)']
else:
 req += [length+'>=4 && '+ext+r' ==> \initialized(message->buffer+(1..2))',good+r' ==> \initialized(&message->buffer['+ext+'?3:1])',good+r' ==> \valid(&message->length) && \valid(&message->pos) && \valid(type)',good+r' ==> \separated(message,type)']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n';ind=r'indirect:message,indirect:message->length'
for beh,cond,result in [('empty',length+'==0','ERROR_INVALID_LENGTH'),('rejected',length+'>0 && !'+good,'ERROR_INVALID_LENGTH'),('accepted',good,'NO_ERROR')]:
 dep=ind+('' if beh=='empty' else ',indirect:message->buffer[0 .. '+('0' if args.scope=='short' else '2')+']');spec+=' behavior '+beh+':\n assumes '+cond+';\n'+r' assigns \result \from '+dep+';\n'+r' ensures \result=='+result+';\n'
 if beh=='accepted':
  spec+=r' assigns message->length \from message->buffer[0..2],'+dep+';\n'+r' assigns message->pos \from indirect:message->buffer[0],'+dep+';\n'+r' assigns *type \from message->buffer[0..3],'+dep+',indirect:type;\n';spec+=r' ensures \initialized(&message->length) && \initialized(&message->pos) && \initialized(type);'+'\n'+r' ensures message->length==\old('+ext+'?'+wire+':'+byte+'[0]);\n'+r' ensures message->pos==\old('+ext+'?4:2);\n'+r' ensures *type==(MqttSnMsgType)\old('+byte+'['+ext+'?3:1]);\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
for rel in [source,'mqtt_sn/mqtt_sn_message.h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_message.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"');(view/rel).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();i=old.index('uint16_t swapInt16(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');(w/'native-macros.txt').write_text(subprocess.check_output(a,text=True))
def assertions(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
body=''
for case in ['empty','one','exttwo','extthree']:
 n={'empty':0,'one':1,'exttwo':2,'extthree':3}[case];body+='{MqttSnMessage m;m.length='+str(n)+';'
 if n:body+='m.buffer[0]='+('(uint8_t)Frama_C_interval(0,255)' if n==1 else '1')+';'
 body+='error_t e='+fn+'(&m,NULL);'+assertions(case,['e==ERROR_INVALID_LENGTH','m.length=='+str(n),r'!\initialized(&m.pos)',r'!\initialized(&m.buffer[1])'])+'}\n'
body+='{static const MqttSnMessage m={.length=3,.buffer={1}};error_t e='+fn+'((MqttSnMessage*)&m,NULL);'+assertions('readonly',['e==ERROR_INVALID_LENGTH','m.length==3','m.pos==0','m.buffer[0]==1'])+'}\n'
if args.scope=='general':
 for lengthval in [2,3,4,255,256,1025,18446744073709551615]:
  for form in ['normal','extended']:
   tag=form+'_'+str(lengthval);body+='{MqttSnMessage m;m.length='+str(lengthval)+'ULL;'
   for i in range(4):body+='m.buffer['+str(i)+']='+('1' if i==0 and form=='extended' else '(uint8_t)Frama_C_interval(0,255)')+';'
   body+='size_t declared=m.buffer[0]==1?256U*m.buffer[1]+m.buffer[2]:m.buffer[0];size_t h=m.buffer[0]==1?4:2;MqttSnMsgType type;error_t e='+fn+'(&m,&type);';ok='('+str(lengthval)+'>=h && declared>=h && declared<='+str(lengthval)+')';body+=assertions(tag,['e==('+ok+'?NO_ERROR:ERROR_INVALID_LENGTH)',ok+' ==> m.length==declared',ok+' ==> m.pos==h',ok+' ==> type==(MqttSnMsgType)m.buffer[h-1]','!'+ok+' ==> m.length=='+str(lengthval),'!'+ok+r' ==> !\initialized(&m.pos)','!'+ok+r' ==> !\initialized(&type)'])+'}\n'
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
