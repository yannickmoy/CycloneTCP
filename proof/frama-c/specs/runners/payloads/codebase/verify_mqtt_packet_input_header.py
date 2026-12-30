"""Investigate MQTT receive/error completion and rejected packet/header/topic input with actual helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=['receive','dispatch','publish'],required=True);p.add_argument('--empty-header',action='store_true');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn={'receive':'mqttClientReceivePacket','dispatch':'mqttClientProcessPacket','publish':'mqttClientProcessPublish'}[args.mode];source='mqtt/mqtt_client_packet.c';profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;pos='context->packetPos';length='context->packetLen';packet='context->packet';proto='context->settings.transportProtocol';req=[];inv=[];helpers=[]
def readable(field,cond='1'):return ['('+cond+r') ==> \valid_read(&'+field+r') && \initialized(&'+field+')']
if args.mode=='receive':
 active='('+length+'==0 || '+pos+'<'+length+')';payload='('+length+'!=0 && '+pos+'<'+length+')';req=readable(length)+readable(pos,length+'!=0')+readable(proto,active)+['('+active+') ==> '+proto+'!=1']+readable(packet,payload)+['('+payload+r') ==> \object_pointer('+packet+') && '+pos+r'<=\block_length('+packet+r')-\offset('+packet+') && '+r'\object_pointer('+packet+'+'+pos+')','('+payload+r') ==> \valid(&'+pos+')'];helpers=['mqttClientReceiveData'];deps='indirect:context,indirect:'+length
 clauses=''
 for name,cond,ret in [('complete',length+'!=0 && '+pos+'>='+length,'NO_ERROR'),('header_error',length+'==0','ERROR_INVALID_PROTOCOL'),('payload_error',payload,'ERROR_INVALID_PROTOCOL')]:
  fr=deps+('' if name=='header_error' else ',indirect:'+pos)+('' if name=='complete' else ',indirect:'+proto);clauses+=' behavior '+name+':\n assumes '+cond+';\n'+r' assigns \result \from '+fr+';\n'
  if name=='payload_error':clauses+=' assigns '+pos+r' \from '+pos+','+fr+';\n'
  clauses+=r' ensures \result=='+ret+';\n'
  if name!='header_error':clauses+=' ensures '+pos+r'==\old('+pos+');\n'
 inv=req+[r'\initialized(&error) && error==NO_ERROR',length+r'==\at('+length+',Pre)',length+'!=0 ==> '+pos+r'==\at('+pos+',Pre)'];loopframe=r'error,n,value,(&context->packetPos)[0..(\at(context->packetLen,Pre)!=0 && \at(context->packetPos,Pre)<\at(context->packetLen,Pre)?0:-1)]'
elif args.mode=='dispatch':
 req=readable(length)+readable(packet)+[r'\valid(&'+pos+')',length+('==0' if args.empty_header else '<=1'),packet+r'==\null || \object_pointer('+packet+')']
 if not args.empty_header:req+=[length+r'==1 ==> \valid_read('+packet+r') && \initialized('+packet+')']
 clauses=r' assigns \result \from indirect:context,indirect:context->packetLen;'+'\n'+r' assigns context->packetPos \from indirect:context;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n'+r' ensures context->packetPos==0 && \initialized(&context->packetPos);'+'\n';helpers=['mqttDeserializeHeader']
else:
 good='(qos==0 || qos==1 || qos==2)';prefix='('+good+' && '+pos+'+2<='+length+')';val='(('+packet+'['+pos+']<<8)|'+packet+'['+pos+'+1])';empty='('+prefix+' && '+val+'==0)';req=readable(packet,good)+readable(pos,good)+readable(length,good)+['('+good+') ==> '+pos+'<=SIZE_MAX-2','('+good+') ==> '+packet+r'==\null || \object_pointer('+packet+')','('+prefix+r') ==> \valid_read('+packet+'+('+pos+'..'+pos+'+1)) && '+r'\initialized('+packet+'+('+pos+'..'+pos+'+1))','('+prefix+') ==> '+val+'<=SIZE_MAX-('+pos+'+2)','('+prefix+') ==> '+val+'==0 || '+pos+'+2+'+val+'>'+length,'('+empty+r') ==> \valid(&'+pos+')'];helpers=['mqttDeserializeString']
 clauses=''
 for name,cond,ret in [('bad_qos','!'+good,'ERROR_INVALID_PACKET'),('missing_prefix',good+' && '+pos+'+2>'+length,'ERROR_BUFFER_OVERFLOW'),('missing_topic',prefix+' && '+pos+'+2+'+val+'>'+length,'ERROR_BUFFER_OVERFLOW'),('empty_topic',empty,'ERROR_INVALID_PACKET')]:
  fr='indirect:qos'+('' if name=='bad_qos' else ',indirect:context,indirect:'+pos+',indirect:'+length)+(',indirect:'+packet+',indirect:'+packet+'['+pos+'..'+pos+'+1]' if name in ['missing_topic','empty_topic'] else '');clauses+=' behavior '+name+':\n assumes '+cond+';\n'+r' assigns \result \from '+fr+';\n'
  if name=='empty_topic':clauses+=' assigns '+pos+r' \from '+pos+','+fr+';\n'
  clauses+=r' ensures \result=='+ret+';\n'
  if name!='bad_qos':clauses+=' ensures '+pos+r'==\old('+pos+')'+('+2' if name=='empty_topic' else '')+';\n'
if args.mode!='dispatch':clauses+=' complete behaviors;\n disjoint behaviors;\n'
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+clauses+'*/\n'
def replace_spec(s,name,replacement):
 m=re.search(r'\b(?:error_t|void) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
rels=['mqtt/'+n+ext for n in ['mqtt_client_packet','mqtt_client_misc','mqtt_client_transport'] for ext in ['.c','.h']]
for rel in rels:
 old=(r/rel).read_text();s=old
 if re.search(r'\b(?:error_t|void) '+fn+r'\(',s):s=replace_spec(s,fn,spec)
 for h in helpers:
  if re.search(r'\b(?:error_t|void) '+h+r'\(',s):s=replace_spec(s,h,'')
 if rel==source and inv:
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   while(1)';assert body.count(mark)==1;body=body.replace(mark,' /*@\n'+''.join(' loop invariant '+x+';\n' for x in inv)+' loop assigns '+loopframe+';\n loop variant 0;\n */\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 if rel==source and args.mode=='publish':
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   //Failed to deserialize Topic Name?';assert body.count(mark)==1;body=body.replace(mark,'   /*@ assert rejected_topic: error!=NO_ERROR || topicLen==0; */\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 if args.mode=='dispatch' and rel=='mqtt/mqtt_client_misc.c':
  ff=next(x for x in inventory.definitions(s) if x['name']=='mqttDeserializeHeader');body=s[ff['body_start']:ff['end']];mark='      loop invariant decoder_iterations: 0<=i<=4;';assert body.count(mark)==1;body=body.replace(mark,mark+'\n      loop invariant caller_short_header: bufferLen<=1;\n      loop invariant header_position: n==1+i;');s=s[:ff['body_start']]+body+s[ff['end']:]
 if args.mode=='dispatch' and rel==source:
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   //Failed to deserialize fixed header?';assert body.count(mark)==1;body=body.replace(mark,'   /*@ assert short_header_error: error==ERROR_INVALID_LENGTH; */\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet','mqtt_client_misc','mqtt_client_transport']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n'+''.join('#include "'+str(view/'mqtt'/(h+'.h'))+'"\n' for h in ['mqtt_client_packet','mqtt_client_misc','mqtt_client_transport']))
sources=[source,'mqtt/mqtt_client_transport.c' if args.mode=='receive' else 'mqtt/mqtt_client_misc.c'];extras=[];native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_TLS_SUPPORT DISABLED' in macros and '#define MQTT_CLIENT_WS_SUPPORT DISABLED' in macros

def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
body=''
if args.mode=='receive':
 for length0 in [1,2,18446744073709551615]:
  body+='{MqttClientContext c;c.packetLen='+str(length0)+'ULL;c.packetPos=Frama_C_unsigned_long_long_interval('+str(length0)+'ULL,18446744073709551615ULL);size_t old=c.packetPos;error_t e='+fn+'(&c);'+asserts('complete_'+str(length0),['e==NO_ERROR','c.packetPos==old',r'!\initialized(&c.packet)',r'!\initialized(&c.settings.transportProtocol)',r'!\initialized(&c.state)'])+'}\n'
 body+='{static const MqttClientContext c={.packetLen=1,.packetPos=1};error_t e='+fn+'((MqttClientContext*)&c);'+asserts('readonly',['e==NO_ERROR','c.packetPos==1'])+'}\n'
 for lo,hi in [(0,0),(2,2147483647),(2147483648,4294967295)]:
  body+='{MqttClientContext c;c.packetLen=0;c.settings.transportProtocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);error_t e='+fn+'(&c);'+asserts('header_'+str(lo),['e==ERROR_INVALID_PROTOCOL','c.packetLen==0',r'!\initialized(&c.packet)',r'!\initialized(&c.packetPos)',r'!\initialized(&c.remainingLen)'])+'}\n'
  for offset in [0,1,2]:
   body+='{MqttClientContext c;uint8_t bytes[2];c.packet=bytes;c.packetPos='+str(offset)+';c.packetLen=Frama_C_unsigned_long_long_interval('+str(offset+1)+'ULL,18446744073709551615ULL);c.settings.transportProtocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);error_t e='+fn+'(&c);'+asserts('payload_'+str(lo)+'_'+str(offset),['e==ERROR_INVALID_PROTOCOL','c.packetPos=='+str(offset),r'!\initialized(bytes+(0..1))',r'!\initialized(&c.remainingLen)',r'!\initialized(&c.state)'])+'}\n'
elif args.mode=='dispatch':
 body+='{MqttClientContext c;c.packet=NULL;c.packetLen=0;error_t e='+fn+'(&c);'+asserts('empty',['e==ERROR_INVALID_LENGTH','c.packetPos==0',r'\initialized(&c.packetPos)',r'!\initialized(&c.state)',r'!\initialized(&c.packetType)',r'!\initialized(&c.callbacks)'])+'}\n'
 if not args.empty_header:
  body+='{MqttClientContext c;uint8_t byte=(uint8_t)Frama_C_interval(0,255);c.packet=&byte;c.packetLen=1;error_t e='+fn+'(&c);'+asserts('one_byte',['e==ERROR_INVALID_LENGTH','c.packetPos==0',r'\initialized(&c.packetPos)',r'!\initialized(&c.state)',r'!\initialized(&c.packetType)',r'!\initialized(&c.callbacks)'])+'}\n'
else:
 body='bool_t dup=Frama_C_interval(-2147483647-1,2147483647),retain=Frama_C_interval(-2147483647-1,2147483647);size_t remaining=Frama_C_unsigned_long_long_interval(0,18446744073709551615ULL);\n'
 for lo,hi in [(3,2147483647),(2147483648,4294967295)]:body+='{MqttQosLevel qos=(MqttQosLevel)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);error_t e='+fn+'(NULL,dup,qos,retain,remaining);'+asserts('bad_qos_'+str(lo),['e==ERROR_INVALID_PACKET'])+'}\n'
 for position,leng in [(0,0),(0,1),(1,1),(1,2),(18446744073709551613,18446744073709551614)]:
  body+='{MqttClientContext c;c.packet=NULL;c.packetPos='+str(position)+'ULL;c.packetLen='+str(leng)+'ULL;MqttQosLevel qos=(MqttQosLevel)Frama_C_interval(0,2);error_t e='+fn+'(&c,dup,qos,retain,remaining);'+asserts('short_'+str(position)+'_'+str(leng),['e==ERROR_BUFFER_OVERFLOW','c.packetPos=='+str(position)+r'ULL',r'!\initialized(&c.state)',r'!\initialized(&c.callbacks)'])+'}\n'
 for position in [0,1,5]:
  for empty in [True,False]:
   body+='{MqttClientContext c;uint8_t bytes[8];bytes['+str(position)+']=0;bytes['+str(position+1)+']='+('0' if empty else '(uint8_t)Frama_C_interval(1,255)')+';c.packet=bytes;c.packetPos='+str(position)+';c.packetLen='+str(position+2)+';MqttQosLevel qos=(MqttQosLevel)Frama_C_interval(0,2);error_t e='+fn+'(&c,dup,qos,retain,remaining);'+asserts(('empty_' if empty else 'missing_')+str(position),['e=='+('ERROR_INVALID_PACKET' if empty else 'ERROR_BUFFER_OVERFLOW'),'c.packetPos=='+str(position+2 if empty else position),r'!\initialized(&c.state)',r'!\initialized(&c.callbacks)',r'!\initialized(&c.packetType)'])+'}\n'
 body+='{static const MqttClientContext c={.packet=NULL,.packetPos=0,.packetLen=1};error_t e='+fn+'((MqttClientContext*)&c,dup,MQTT_QOS_LEVEL_2,retain,remaining);'+asserts('readonly',['e==ERROR_BUFFER_OVERFLOW','c.packetPos==0'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
for src in [view/x for x in sources[1:]]+extras:a.insert(a.index('-then'),str(src))
a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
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
