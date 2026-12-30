"""Short MQTT-SN response rejection with exact parser bodies and unread packet/context fields."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
names=['GwInfo','RegAck','PubAck','PubRec','PubRel','PubComp','SubAck','UnsubAck']
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=names,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClientProcess'+args.function;parser='mqttSnParse'+args.function;wire='MqttSn'+args.function;source='mqtt_sn/mqtt_sn_client_message.c';profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier'
spec=r'''/*@
 requires \valid_read(message);
 requires \initialized(&message->pos) && \initialized(&message->length);
 requires message->pos<=sizeof(message->buffer);
 requires message->pos<=message->length && message->length-message->pos<sizeof(WIRE);
 terminates \true;
 exits \false;
 assigns \result \from indirect:message,indirect:message->pos,indirect:message->length;
 ensures \result==ERROR_INVALID_LENGTH;
*/
'''.replace('WIRE',wire)
for rel in [source,source[:-1]+'h','mqtt_sn/mqtt_sn_message.h']:
 old=(r/rel).read_text();s=old;name=parser if rel.endswith('/mqtt_sn_message.h') else fn;i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+('' if name==parser else spec)+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_sn_client_message','mqtt_sn_message']:s=s.replace('#include "mqtt_sn/'+h+'.h"','#include "'+str(view/'mqtt_sn'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_message.h')+'"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client_message.h')+'"\n')
s=(r/'mqtt_sn/mqtt_sn_message.c').read_text();ff=next(x for x in inventory.definitions(s) if x['name']==parser);body=s[ff['start']:ff['end']];helper=view/'parser.c';helper.write_text('#include "'+str(view/'profile.h')+'"\n'+body+'\n');v.write_json(w/'parser-body.json',{'source':'mqtt_sn/mqtt_sn_message.c','sha256':v.digest(r/'mqtt_sn/mqtt_sn_message.c'),'function':parser,'exact_body_tokens':True,'definition_and_declaration_contracts_removed_in_view':True});unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'target_preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
def ass(tag,terms):return ''.join('/*@ assert case_'+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
def call(ctx,msg,addr='&addr'):return 'error_t e='+fn+'('+ctx+','+msg+(','+addr+',port' if args.function=='GwInfo' else '')+');\n'
body='IpAddr addr;uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);size_t missing=(size_t)Frama_C_unsigned_int_interval(0,sizeof('+wire+')-1);\n'
for position,mode in [(p,m) for p in [0,1,1023,1024] for m in ['null','partial','alias']]:
 body+='{MqttSnClientContext c;MqttSnMessage m;size_t pos='+str(position)+';'
 msg='c.message' if mode=='alias' else 'm';body+=msg+'.pos=pos;'+msg+'.length=pos+missing;'+call('NULL' if mode=='null' else '&c','&'+msg,addr='NULL' if mode=='null' else '&addr')+ass(mode+'_'+str(position),['e==ERROR_INVALID_LENGTH',msg+'.pos==pos && '+msg+'.length==pos+missing',r'!\initialized(&'+msg+'.buffer[0]) && !'+r'\initialized(&'+msg+'.buffer[MQTT_SN_MAX_MSG_SIZE-1])',r'!\initialized(&c.state) && !\initialized(&c.socket) && !\initialized(&c.msgType)',r'!\initialized(&addr)'])+'}\n'
body+='{static const MqttSnClientContext c={0};static const MqttSnMessage m={.pos=0,.length=sizeof('+wire+')-1};'+call('(MqttSnClientContext*)&c','&m')+ass('readonly',['e==ERROR_INVALID_LENGTH','m.pos==0 && m.length==sizeof('+wire+')-1','c.state==0',r'!\initialized(&addr)'])+'}\n'
body+='{static const MqttSnClientContext c={0};MqttSnMessage m;m.pos=MQTT_SN_MAX_MSG_SIZE;m.length=MQTT_SN_MAX_MSG_SIZE+sizeof('+wire+')-1;'+call('(MqttSnClientContext*)(&c+1)','&m',addr='NULL')+ass('onepast',['e==ERROR_INVALID_LENGTH','m.pos==MQTT_SN_MAX_MSG_SIZE && m.length==MQTT_SN_MAX_MSG_SIZE+sizeof('+wire+')-1',r'!\initialized(&m.buffer[0]) && !\initialized(&m.buffer[MQTT_SN_MAX_MSG_SIZE-1])'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe','-inline-calls',parser]
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe','-inline-calls',parser];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if '-wp-model' in ev:
 i=ev.index('-wp-model');del ev[i:i+2]
assert a.count('-wp-model')==1
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
