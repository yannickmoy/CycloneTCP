"""MQTT CONNECT formatter invalid-version and small-buffer early returns with actual string serialization."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--buffer',type=int,choices=[1,10,1024],default=1024);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientFormatConnect';source='mqtt/mqtt_client_packet.c';profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;small=args.buffer<11;version='context->settings.version';valid='('+version+'==3 || '+version+'==4)';req=[r'\valid_read(&'+version+r') && \initialized(&'+version+')']
if small:req+=[valid+r' ==> \object_pointer(&context->buffer[0])']
else:req += [version+'!=3 && '+version+'!=4']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+r' assigns \result \from indirect:context,indirect:'+version+';\n'+r' ensures \result==('+valid+'?ERROR_BUFFER_OVERFLOW:ERROR_INVALID_VERSION);\n*/\n'
helpers=['mqttSerializeString'];rels=['mqtt/'+n+ext for n in ['mqtt_client_packet','mqtt_client_misc'] for ext in ['.c','.h']]
def replace_spec(s,name,replacement):
 m=re.search(r'\b(?:error_t|void) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
for rel in rels:
 old=(r/rel).read_text();s=old
 if 'error_t '+fn+'(' in s:s=replace_spec(s,fn,spec)
 if 'error_t mqttSerializeString(' in s:s=replace_spec(s,'mqttSerializeString','')
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  for name,n in [('MQTT_PROTOCOL_NAME_3_1',6),('MQTT_PROTOCOL_NAME_3_1_1',4)]:
   i=body.index('&n, '+name+',');a=body.rfind('      error =',0,i);assert a>=0;body=body[:a]+'      /*@ assert literal_length_'+str(n)+': strlen('+name+')=='+str(n)+'; */\n'+body[a:]
  mark='   //Any error to report?';assert body.count(mark)==1;body=body.replace(mark,'   /*@ assert early_error: error==ERROR_INVALID_VERSION || error==ERROR_BUFFER_OVERFLOW; */\n'+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet','mqtt_client_misc']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n'+''.join('#include "'+str(view/'mqtt'/(h+'.h'))+'"\n' for h in ['mqtt_client_packet','mqtt_client_misc']))
sources=[source,'mqtt/mqtt_client_misc.c'];extras=[];native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer)];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical_with_selected_buffer':True,'buffer':args.buffer,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_BUFFER_SIZE '+str(args.buffer) in macros and '#define MQTT_CLIENT_TLS_SUPPORT DISABLED' in macros and '#define MQTT_CLIENT_WS_SUPPORT DISABLED' in macros
body='bool_t clean=Frama_C_interval(-2147483647-1,2147483647);\n'
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
for lo,hi in [(0,2),(5,2147483647),(2147483648,4294967295)]+([(3,3),(4,4)] if small else []):
 body+='{MqttClientContext c;MqttVersion version=(MqttVersion)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.settings.version=version;error_t e='+fn+'(&c,clean);'+asserts('case_'+str(lo),['e=='+('ERROR_BUFFER_OVERFLOW' if lo in [3,4] else 'ERROR_INVALID_VERSION'),'c.settings.version==version']+[r'!\initialized(&c.'+x+')' for x in ['buffer','settings.clientId','settings.willMessage','settings.username','settings.password','state','packet','packetLen','packetPos']])+'}\n'
for ver in [0,4294967295]+([3,4] if small else []):body+='{static const MqttClientContext c={.settings={.version=(MqttVersion)'+str(ver)+'U}};error_t e='+fn+'((MqttClientContext*)&c,clean);'+asserts('readonly_'+str(ver),['e=='+('ERROR_BUFFER_OVERFLOW' if ver in [3,4] else 'ERROR_INVALID_VERSION'),'c.settings.version=='+str(ver)+'U','c.buffer[0]==0','c.packet==NULL','c.packetLen==0'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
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
