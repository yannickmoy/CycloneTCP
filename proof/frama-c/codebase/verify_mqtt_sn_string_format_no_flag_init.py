"""MQTT-SN string formatting with actual header and swap bodies; explicit library-model boundary."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['PingReq','WillTopic','WillTopicUpd'],required=True);p.add_argument('--scope',choices=['general','empty'],default='general');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);(view/'common').mkdir();fn='mqttSnFormat'+args.function;source='mqtt_sn/mqtt_sn_message.c';profile=run/'mqtt_sn__mqtt_sn_message.c';target=profile/fn;ping=args.function=='PingReq';empty=args.scope=='empty';arg='clientId' if ping else 'topicName';n='strlen('+arg+')';oldn=r'\old('+n+')';payloadn=n if ping else '('+n+'==0?0:'+n+'+1)';opn=oldn if ping else '('+oldn+'==0?0:'+oldn+'+1)';hs='('+opn+'+2<255?2:4)';framehs='('+payloadn+'+2<255?2:4)';total=opn+'+'+hs;frametotal=payloadn+'+'+framehs;kind='MQTT_SN_MSG_TYPE_'+args.function.upper();req=[r'\valid(message)'];helpers=['swapInt16','mqttSnFormatHeader']
if empty and not ping:
 req += [r'\valid_read(topicName)',r'\initialized(topicName)',r'topicName[0]==0'];total=frametotal='2';hs='2';deps=r'indirect:message,indirect:topicName,indirect:topicName[0]'
else:
 req += ['valid_read_string('+arg+')',r'\initialized('+arg+'+(0..'+n+'))',n+'<=MQTT_SN_MAX_MSG_SIZE-'+('4' if ping else '5')]
 req += [((arg+'[0]!=0 ==> ') if not ping else '')+r'\separated(message,'+arg+'+(0..'+n+'))']
 # Diagnostic: omit unsupported by-value union initialization predicate; retain all generated checks.
 if empty:req += [n+'==0']
 deps=arg+'[0..'+n+'],'+('flags,' if not ping else '')+'indirect:'+arg+',indirect:'+arg+'[0..'+n+'],indirect:message'
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+r' assigns message->buffer[0..'+frametotal+r'],message->length \from '+deps+';\n'+r' assigns \result \from \nothing;'+'\n'+r' ensures \result==NO_ERROR;'+'\n'+r' ensures message->length=='+total+';\n'+r' ensures \initialized(&message->length);'+'\n'+r' ensures \initialized(message->buffer+(0..message->length));'+'\n'+r' ensures message->buffer[message->length]==0;'+'\n'+r' ensures message->buffer[0]==('+hs+'==2?message->length:1);\n'+r' ensures '+hs+r'==4 ==> message->buffer[1]==message->length/256 && message->buffer[2]==message->length%256;'+'\n'+r' ensures message->buffer['+hs+'-1]=='+kind+';\n'
if not empty:
 if not ping:spec+=r' ensures '+oldn+r'!=0 ==> message->buffer['+hs+r']==\old(flags.all);'+'\n'
 spec+=r' ensures \forall integer i; 0<=i<'+oldn+' ==> message->buffer['+hs+('' if ping else '+1')+r'+i]==(uint8_t)\old('+arg+'[i]);\n'
spec+='*/\n'
def replace_spec(s,name,replacement):
 i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
for rel in [source,'mqtt_sn/mqtt_sn_message.h']:
 old=(r/rel).read_text();s=replace_spec(old,fn,spec)
 s=replace_spec(s,'mqttSnFormatHeader','')
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_message.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"');(view/rel).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();i=old.index('uint16_t swapInt16(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');(w/'native-macros.txt').write_text(subprocess.check_output(a,text=True))
def assertions(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
body=''
lengths=[0] if empty else [0,1,2,251,252,253,254,255,1019 if not ping else 1020]
for size in lengths:
 pn=size if ping or size==0 else size+1;h=2 if pn+2<255 else 4;text='A'*size;body+='{MqttSnMessage m;char text[]='+json.dumps(text)+';'
 if not ping:body+='MqttSnFlags flags;flags.all=Frama_C_unsigned_int_interval(0,255);'
 body+='error_t e='+fn+'(&m,'+('flags,' if not ping else '')+'text);'
 terms=['e==NO_ERROR','m.length=='+str(pn+h),'m.buffer['+str(pn+h)+']==0','m.buffer['+str(h-1)+']=='+kind,r'!\initialized(&m.pos)']
 if size:terms+=['m.buffer['+str(h+(not ping))+']==65']
 if size and not ping:terms+=['m.buffer['+str(h)+']==flags.all']
 body+=assertions('size_'+str(size),terms)+'}\n'
if not ping:
 for off in [0,1,2,1024]:
  body+='{MqttSnMessage m;m.buffer['+str(off)+']=0;MqttSnFlags flags;flags.all=Frama_C_unsigned_int_interval(0,255);error_t e='+fn+'(&m,flags,(char*)&m.buffer['+str(off)+']);'+assertions('alias_'+str(off),['e==NO_ERROR','m.length==2','m.buffer[0]==2','m.buffer[1]=='+kind,'m.buffer[2]==0',r'!\initialized(&m.pos)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(view/source)+'"\n#include "'+str(view/'common/cpu_endian.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split' and not x.endswith('/Common/cpu_endian.c')];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed'];a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c'),'-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and not x.endswith('/Common/cpu_endian.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if '-wp-model' in ev:
 i=ev.index('-wp-model');del ev[i:i+2]
assert sum(x=='-wp-model' for x in a)==1 and a[a.index('-wp-model')+1]=='Typed'
assert not any(x.endswith('/Common/cpu_endian.c') for x in a+ev)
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
