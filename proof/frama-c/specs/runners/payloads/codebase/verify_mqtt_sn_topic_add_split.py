"""MQTT-SN topic insertion candidate with guarded lookup requirements and original executable C."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['general','long'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClientAddTopic';source='mqtt_sn/mqtt_sn_client_misc.c';profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier'
short='strlen(topicName)<=MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN';match=r'(\exists integer j; proofMqttSnFirstTopicMatch(context,topicName,j))';nomatch='!'+match;free=r'(\exists integer j; 0<=j<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && context->topicTable[j].topicName[0]==0)';firstfree=r'0<=j<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && context->topicTable[j].topicName[0]==0 && (\forall integer k;0<=k<j ==> context->topicTable[k].topicName[0]!=0)'
spec=r'''/*@
 requires valid_read_string(topicName);
 requires \initialized(topicName+(0 .. strlen(topicName)));
 requires SHORT ==> \valid(context);
 requires \forall integer j; SHORT && 0<=j<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k;0<=k<j ==> strcmp(&context->topicTable[k].topicName[0],topicName)!=0) ==> valid_read_string(&context->topicTable[j].topicName[0]) && strlen(&context->topicTable[j].topicName[0])<=MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN && \initialized(&context->topicTable[j].topicName[0]+(0 .. strlen(&context->topicTable[j].topicName[0])));
 requires \forall integer j; SHORT && NOMATCH && FIRSTFREE ==> \separated(&context->topicTable[j].topicName[0]+(0 .. strlen(topicName)),topicName+(0 .. strlen(topicName)));
 terminates \true;
 exits \false;
 behavior long_name:
  assumes !SHORT;
  assigns \result \from indirect:topicName,indirect:topicName[0 .. strlen(topicName)];
  ensures \result==ERROR_INVALID_LENGTH;
 behavior existing:
  assumes SHORT && MATCH;
  assigns \result,context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId;
  ensures \result==NO_ERROR;
  ensures \forall integer j; proofMqttSnFirstTopicMatch{Pre}(context,topicName,j) ==> context->topicTable[j].topicId==topicId && \initialized(&context->topicTable[j].topicId);
 behavior inserted:
  assumes SHORT && NOMATCH && FREE;
  assigns \result,context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId,context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0 .. MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN];
  ensures \result==NO_ERROR;
  ensures inserted_id: \forall integer j; \at((FIRSTFREE),Pre) ==> context->topicTable[j].topicId==topicId;
  ensures inserted_id_initialized: \forall integer j; \at((FIRSTFREE),Pre) ==> \initialized(&context->topicTable[j].topicId);
  ensures inserted_name_initialized: \forall integer j; \at((FIRSTFREE),Pre) ==> \initialized(&context->topicTable[j].topicName[0]+(0 .. \old(strlen(topicName))));
  ensures inserted_name_contents: \forall integer j; \at((FIRSTFREE),Pre) ==> (\forall integer k;0<=k<=\old(strlen(topicName)) ==> context->topicTable[j].topicName[k]==\at(topicName[k],Pre));
 behavior full:
  assumes SHORT && NOMATCH && !FREE;
  assigns \result;
  ensures \result==ERROR_OUT_OF_RESOURCES;
 complete behaviors;
 disjoint behaviors;
*/
'''
for k,val in [('FIRSTFREE',firstfree),('NOMATCH',nomatch),('MATCH',match),('SHORT',short),('FREE',free)]:spec=spec.replace(k,'('+val+')')
if args.scope=='long':spec=spec.replace(' terminates',r' requires strlen(topicName)>MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN;'+'\n terminates')
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];marker='   for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)';assert body.count(marker)==2
  inv1=r'''   /*@
    loop invariant 0<=i<=MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
    loop invariant \forall integer j;0<=j<i ==> strcmp(&context->topicTable[j].topicName[0],topicName)!=0;
    loop assigns i;
    loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
   */
''';inv2=r'''   /*@
    loop invariant 0<=i<=MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
    loop invariant \forall integer j;0<=j<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE ==> strcmp(&context->topicTable[j].topicName[0],topicName)!=0;
    loop invariant \forall integer j;0<=j<i ==> context->topicTable[j].topicName[0]!=0;
    loop assigns i;
    loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
   */
''';parts=body.split(marker);body=parts[0]+inv1+marker+parts[1]+inv2+marker+parts[2];s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client_misc.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client_misc.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');s=installed.read_text();f=next(x for x in inventory.definitions(s) if x['name']=='strcmp');model=view/'strcmp.c';model.write_text('#include <string.h>\n'+s[f['start']:f['end']]+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(model)+'"\n#include "'+str(view/source)+'"\n')
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
body=''
for n in [33,64]:
 body+='{const char topic[]='+json.dumps('A'*n)+';error_t e='+fn+'(NULL,topic,65535);'+ass('long_'+str(n),['e==ERROR_INVALID_LENGTH'])+'}\n'
if args.scope=='general':
 for mode in ['match','insert','full','empty','alias']:
  body+='{MqttSnClientContext c;uint16_t id=(uint16_t)Frama_C_unsigned_int_interval(0,65535);'
  body+=''.join('c.topicTable['+str(i)+'].topicName['+str(j)+']=0;' for i in range(10) for j in range(33))
  for i in range(10):
   text='X'+str(i)
   if mode in ['insert','empty'] and i>=5:text=''
   if mode in ['match','alias'] and i==5:text='target'
   for j,ch in enumerate(text+'\0'):body+='c.topicTable['+str(i)+'].topicName['+str(j)+']='+str(ord(ch))+';'
  topic='c.topicTable[5].topicName' if mode=='alias' else '""' if mode=='empty' else '"target"';body+='error_t e='+fn+'(&c,'+topic+',id);'+ass(mode,['e=='+('ERROR_OUT_OF_RESOURCES' if mode=='full' else 'NO_ERROR'),r'!\initialized(&c.state) && !\initialized(&c.timeout)',r'!\initialized(&c.topicTable[0].topicId) && !\initialized(&c.topicTable[9].topicId)'])
  if mode!='full':body+=ass(mode+'_updated',['c.topicTable[5].topicId==id',r'\initialized(&c.topicTable[5].topicId)','c.topicTable[5].topicName[0]=='+('0' if mode=='empty' else '116')])
  body+='}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed'];a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe'];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]

# The installed model body is copied verbatim; only ACSL loop hints are added.
import inventory
installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');source=installed.read_text();f=next(x for x in inventory.definitions(source) if x['name']=='strcpy');body=source[f['start']:f['end']]
assert body.lstrip().startswith('char* strcpy(')
loop=r"""/*@
 loop invariant 0<=i<=\at(strlen(src),LoopEntry)<=MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN;
 loop invariant \valid_read(src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \initialized(src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant src[\at(strlen(src),LoopEntry)]==0;
 loop invariant \forall integer k;0<=k<\at(strlen(src),LoopEntry) ==> src[k]!=0;
 loop invariant \valid(dest+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \separated(dest+(0 .. \at(strlen(src),LoopEntry)),src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \forall integer k;0<=k<i ==> dest[k]==src[k];
 loop invariant \initialized(dest+(0 .. i-1));
 loop assigns i,dest[0 .. \at(strlen(src),LoopEntry)];
 loop variant \at(strlen(src),LoopEntry)-i;
 */
 """
actual=body.replace('for (i = 0;',loop+'for (i = 0;');actual=actual.replace('return dest;',r"""/*@ assert source_end: src[i]==0; */
 /*@ assert source_prefix: \forall integer k;0<=k<i ==> src[k]!=0; */
 /*@ assert source_length: strlen(src)==i; */
 /*@ assert copied_length: strlen(dest)==i; */
 /*@ assert equal_bytes: \forall integer k;0<=k<=i ==> dest[k]==src[k]; */
 return dest;""");assert v.verify.tokens(actual)==v.verify.tokens(body)
libc=view/'libc';libc.mkdir();header=(r/'proof/frama-c/models/string-no-non-escaping/string.h').read_text();i=header.index('extern char *strcpy(');start=header.rfind('/*@',0,i);end=header.index('*/',start)+2;assert not header[end:i].strip();header=header[:start]+header[i:];(libc/'string.h').write_text(header)
# Header relative axiom include resolves identically through this copied sibling.
import shutil
shutil.copyfile(r/'proof/frama-c/models/string-no-non-escaping/__fc_string_axiomatic.h',libc/'__fc_string_axiomatic.h')
model=libc/'strcpy.c';model.write_text('#include "'+str(view/'profile.h')+'"\n#include "'+str(libc/'string.h')+'"\n'+actual+'\n')
v.write_json(w/'model-body.json',{'installed_source':str(installed),'installed_sha256':v.digest(installed),'body_tokens_unchanged':True,'scope':'call-specific strlen(src)<=32; not general strcpy proof','native_libc_binary_proved':False})
def actual_command(cmd):
 out=[]
 for x in cmd:
  x=x.replace(str(r/'proof/frama-c/models/string-no-non-escaping/string.h'),str(libc/'string.h'))
  out.append(x)
 i=out.index('-then');out[i:i]=[str(model),'-inline-calls','strcpy']
 if '-rte-initialized' in out:out[out.index('-rte-initialized')+1]=fn+',strcpy'
 return out
a=actual_command(a);ev=actual_command(ev)

a+=['-wp-split']
extra={installed,wp_src,eva_src,entry,unit,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
