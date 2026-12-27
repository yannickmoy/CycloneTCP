"""Investigate default-buffer subscription formatting with partial writes and ordered topic aliases."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Subscribe','Unsubscribe'],required=True);p.add_argument('--buffer-size',type=int,choices=[1024],default=1024);p.add_argument('--scope',choices=['long'],default='long');p.add_argument('--implementation',choices=['modular','inlined'],default='inlined');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientFormat'+args.function;profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;helper='mqttSerializeShort'
L='strlen(topic)';oldL=r'\old(strlen(topic))';sub=args.function=='Subscribe';limit=1014 if sub else 1015;bodylen=L+(' + 5' if sub else ' + 4');H='(('+bodylen+')<128?3:2)';oldH='(('+oldL+(' + 5' if sub else ' + 4')+')<128?3:2)';ready=L+'<='+str(limit);copied=L+'<=1015';nextid=r'(\old(context->packetId)==65535?1:\old(context->packetId)+1)'
req=[r'\valid(&context->packetId) && \initialized(&context->packetId)',r'\object_pointer(&context->buffer[0])',r'\valid(context->buffer+(5 .. 6))','valid_read_string(topic)',r'\initialized(topic+(0 .. '+L+'))',L+'<=SIZE_MAX-9',r'\separated(topic+(0 .. '+L+'),&context->packetId)',r'\separated(topic+(0 .. '+L+'),context->buffer+(5 .. 6))',copied+r' ==> \valid(context->buffer+(7 .. 8+'+L+'))',copied+r' ==> \object_pointer(context->buffer+9)',copied+r' ==> \separated(topic+(0 .. '+L+'-1),context->buffer+(9 .. 8+'+L+'))',ready+r' ==> \valid(context->buffer+('+H+' .. 4))',ready+r' ==> \valid(&context->packet) && \valid(&context->packetLen)']
if sub:req.append(ready+r' ==> \valid(context->buffer+(9+'+L+'))')
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)
if args.scope=='long':spec+=' requires '+L+'>1015;\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n'
ind=r'indirect:context,indirect:topic,indirect:topic[0 .. '+L+']';iddeps=r'context->packetId,indirect:context->packetId,indirect:context'
cases=[('topic_long',L+'>1015',False,False)]+([('qos_full',L+'==1015',True,False)] if sub else [])+[('ready',ready,True,True)]
for behavior,cond,string_written,success in cases:
 spec+=' behavior '+behavior+':\n assumes '+cond+';\n'
 spec+=r' assigns context->packetId \from '+iddeps+';\n'
 spec+=r' assigns context->buffer[5 .. 6] \from '+iddeps+';\n'
 spec+=r' assigns \result \from '+ind+';\n'
 spec+=r' ensures context->packetId=='+nextid+';\n'+r' ensures \initialized(&context->packetId);'+'\n'
 spec+=r' ensures context->buffer[5]==((context->packetId>>8)&255) && context->buffer[6]==(context->packetId&255);'+'\n'+r' ensures \initialized(context->buffer+(5 .. 6));'+'\n'
 if string_written:
  spec+=r' assigns context->buffer[7 .. 8] \from topic[0 .. '+L+'],'+ind+';\n'
  spec+=r' assigns context->buffer[9 .. 8+'+L+r'] \from topic[0 .. '+L+'-1],topic[0 .. '+L+'],'+ind+';\n'
  spec+=' ensures context->buffer[7]=='+oldL+'/256 && context->buffer[8]=='+oldL+'%256;\n'
  spec+=r' ensures \forall integer k;0<=k<'+oldL+' ==> context->buffer[9+k]==(topic+k==(char*)&context->buffer[7]?'+oldL+'/256:topic+k==(char*)&context->buffer[8]?'+oldL+r'%256:(uint8_t)\old(topic[k]));'+'\n'
  spec+=r' ensures \initialized(context->buffer+(7 .. 8+'+oldL+'));\n'
 if success:
  if sub:
   spec+=r' assigns context->buffer[9+'+L+r'] \from qos,'+ind+';\n'
   spec+=' ensures context->buffer[9+'+oldL+']==(uint8_t)qos;\n'+r' ensures \initialized(context->buffer+(9+'+oldL+'));\n'
  spec+=r' assigns context->buffer['+H+r' .. 4] \from topic[0 .. '+L+'],'+ind+';\n'
  spec+=r' assigns context->packet \from context,'+ind+';\n'
  spec+=r' assigns context->packetLen \from topic[0 .. '+L+'],'+ind+';\n'
  spec+=' ensures context->packet==context->buffer+'+oldH+' && context->packetLen=='+oldL+(' + 10 - ' if sub else ' + 9 - ')+oldH+';\n'
  spec+=' ensures context->buffer['+oldH+']=='+('130' if sub else '162')+';\n'
  rem='('+oldL+(' + 5)' if sub else ' + 4)')
  spec+=' ensures context->buffer['+oldH+'+1]=='+rem+'%128+('+rem+'>=128?128:0);\n'
  spec+=' ensures '+rem+'>=128 ==> context->buffer[4]=='+rem+'/128;\n'
  spec+=r' ensures \initialized(context->buffer+('+oldH+r' .. 4)) && \initialized(&context->packet) && \initialized(&context->packetLen);'+'\n'
 spec+=r' ensures \result=='+('NO_ERROR' if success else 'ERROR_BUFFER_OVERFLOW')+';\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
if args.scope=='long':
 spec='/*@\n'+''.join(' requires '+x+';\n' for x in req[:8])+ ' requires strlen(topic)>1015;\n'+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+r' assigns context->packetId,context->buffer[5 .. 6] \from '+iddeps+';\n'+r' assigns \result \from \nothing;'+'\n'+r' ensures \result==ERROR_BUFFER_OVERFLOW;'+'\n'+r' ensures context->packetId=='+nextid+';\n'+r' ensures context->buffer[5]==((context->packetId>>8)&255) && context->buffer[6]==(context->packetId&255);'+'\n'+r' ensures \initialized(&context->packetId) && \initialized(context->buffer+(5 .. 6));'+'\n*/\n'

for rel in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/rel).read_text();s=old
 if 'packet.' in rel:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 elif args.implementation=='inlined':
  for hfn in ['mqttSerializeShort','mqttSerializeString','mqttSerializeByte','mqttSerializeHeader']:
   i=s.index('error_t '+hfn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if rel.endswith('.c'):
   i=s.index('error_t mqttSerializeHeader(');j=s.index('   for(i = 0; i < k; i++)',i);a=s.rfind('/*@',i,j);z=s.index('*/',a)+2;loop=r'''/*@ ghost const size_t mqttProofHeaderInitialLength = remainingLen; */
 /*@
 loop invariant 0<=i<=k && 1<=k<=2;
 loop invariant k==(mqttProofHeaderInitialLength<128?1:2) && n==4-k;
 loop invariant remainingLen==(i==0?mqttProofHeaderInitialLength:i==1?mqttProofHeaderInitialLength/128:0);
 loop invariant \initialized(&i) && \initialized(&n) && \initialized(&k) && \initialized(&remainingLen) && \initialized(&header) && \initialized(&mqttProofHeaderInitialLength);
 loop invariant header->type==type && header->dup==0 && header->qos==1 && header->retain==0;
 loop invariant i<1 || (header->length[0]==mqttProofHeaderInitialLength%128+(k==2?128:0) && \initialized(&header->length[0]));
 loop invariant i<2 || (header->length[1]==mqttProofHeaderInitialLength/128 && \initialized(&header->length[1]));
 loop assigns i,remainingLen,header->length[0 .. k-1];
 loop variant k-i;
 */''';s=s[:a]+loop+s[z:]
 if rel=='mqtt/mqtt_client_packet.c':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   //Write the Topic Filter to the output buffer';assert body.count(mark)==1
  cuts=r'''   /*@ assert saved_id: context->packetId==(\at(context->packetId,Pre)==65535?1:\at(context->packetId,Pre)+1); */
   /*@ assert prefix: n==7 && context->buffer[5]==((context->packetId>>8)&255) && context->buffer[6]==(context->packetId&255); */
   /*@ assert prefix_init: \initialized(&n) && \initialized(&context->packetId) && \initialized(context->buffer+(5 .. 6)); */
   /*@ assert stable_topic: valid_read_string(topic) && strlen(topic)==\at(strlen(topic),Pre); */
   /*@ assert topic_overflow: (size_t)(9+strlen(topic))>MQTT_CLIENT_BUFFER_SIZE; */
'''
  body=body.replace(mark,cuts+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n')
checks={}
for rel in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;checks[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_MAX_HEADER_SIZE 5' in macros and '#define MQTT_CLIENT_BUFFER_SIZE '+str(args.buffer_size)+'\n' in macros
entry=w/'entry.c';body=''
lengths=[0,1,122,123,124,1014,1015,1016] if args.scope=='general' else [1016,1024,2048]
for n in lengths:
 for initial in [0,65535]:
  tag=str(n)+'_'+str(initial);ident=1;success=n<=limit;written=n<=1015;h=3 if n+(5 if sub else 4)<128 else 2
  body+='{MqttClientContext c;const char *topic='+json.dumps('T'*n)+';c.packetId='+str(initial)+';error_t error='+fn+'(&c,topic'+(',MQTT_QOS_LEVEL_2' if sub else '')+');\n'
  body+='/*@ assert status_'+tag+': error=='+('NO_ERROR' if success else 'ERROR_BUFFER_OVERFLOW')+' && c.packetId==1 && c.buffer[5]==0 && c.buffer[6]==1; */\n'
  if written:
   body+='/*@ assert length_'+tag+': c.buffer[7]=='+str(n//256)+' && c.buffer[8]=='+str(n%256)+'; */\n'
   if n:body+='/*@ assert payload_'+tag+': c.buffer[9]==84 && c.buffer['+str(8+n)+']==84; */\n'
  else:body+='/*@ assert no_string_'+tag+r': !\initialized(&c.buffer[7]) && !\initialized(&c.buffer[8]); */'+'\n'
  if success:
   rem=n+(5 if sub else 4);body+='/*@ assert packet_'+tag+': c.packet==c.buffer+'+str(h)+' && c.packetLen=='+str(n+(10 if sub else 9)-h)+' && c.buffer['+str(h)+']=='+str(130 if sub else 162)+' && c.buffer['+str(h+1)+']=='+str(rem%128+(128 if rem>=128 else 0))+(' && c.buffer[4]=='+str(rem//128) if rem>=128 else '')+(' && c.buffer['+str(9+n)+']==2' if sub else '')+'; */\n'
  else:body+='/*@ assert no_packet_'+tag+r': !\initialized(&c.packet) && !\initialized(&c.packetLen); */'+'\n'
  body+='/*@ assert frame_'+tag+r': !\initialized(&c.state) && !\initialized(&c.packetPos) && !\initialized(&c.packetType); */'+'\n}\n'
if args.scope=='general':
 for pos,n in [(0,0),(2,2),(3,1),(7,1),(7,2),(8,0),(8,1)]:
  tag=str(pos)+'_'+str(n);body+='{MqttClientContext c;c.packetId=0;'+''.join('c.buffer['+str(pos+k)+']='+str(65+k)+';' for k in range(n))+'c.buffer['+str(pos+n)+']=0;error_t error='+fn+'(&c,(const char*)c.buffer+'+str(pos)+(',MQTT_QOS_LEVEL_2' if sub else '')+');\n'
  vals=[0 if pos+k==7 else n if pos+k==8 else 65+k for k in range(n)];body+='/*@ assert alias_'+tag+': error==NO_ERROR && c.packetId==1'+''.join(' && c.buffer['+str(9+k)+']=='+str(val) for k,val in enumerate(vals))+'; */\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_packet.c')]=str(view/'mqtt/mqtt_client_packet.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'mqtt/mqtt_client_misc.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'mqtt/mqtt_client_misc.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','mqttSerializeShort,mqttSerializeString,mqttSerializeByte,mqttSerializeHeader'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','mqttSerializeShort,mqttSerializeString,mqttSerializeByte,mqttSerializeHeader']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=600)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
