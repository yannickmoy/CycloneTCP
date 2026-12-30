"""Prove inactive/disabled keep-alive preserves even a read-only, partly initialized context."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientCheckKeepAlive';profile=run/'mqtt__mqtt_client_misc.c';target=profile/fn
spec=r'''/*@
 requires \valid_read(&context->state) && \initialized(&context->state);
 requires context->state==MQTT_CLIENT_STATE_IDLE || context->state==MQTT_CLIENT_STATE_PACKET_SENT ==> \valid_read(&context->settings.keepAlive) && \initialized(&context->settings.keepAlive);
 requires (context->state!=MQTT_CLIENT_STATE_IDLE && context->state!=MQTT_CLIENT_STATE_PACKET_SENT) || context->settings.keepAlive==0;
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
*/
'''
for rel in ['mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt/mqtt_client_misc.h"','#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/'mqtt/mqtt_client_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=''
for lo,hi in [(0,2),(4,5),(7,2147483647),(2147483648,4294967295)]:
 body+='{MqttClientState state=(MqttClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);MqttClientContext c;c.state=state;error_t error=mqttClientCheckKeepAlive(&c);\n'
 body+=r'/*@ assert inactive_'+str(lo)+r': error==NO_ERROR && c.state==state && !\initialized(&c.settings.keepAlive) && !\initialized(&c.keepAliveTimestamp) && !\initialized(&c.packet) && !\initialized(&c.packetLen) && !\initialized(&c.packetPos); */'+'\n}\n'
for state in ['MQTT_CLIENT_STATE_IDLE','MQTT_CLIENT_STATE_PACKET_SENT']:
 body+='{MqttClientContext c;c.state='+state+';c.settings.keepAlive=0;error_t error='+fn+'(&c);\n'
 body+=r'/*@ assert disabled_'+state+': error==NO_ERROR && c.state=='+state+r' && c.settings.keepAlive==0 && !\initialized(&c.keepAliveTimestamp) && !\initialized(&c.packet) && !\initialized(&c.packetLen) && !\initialized(&c.packetPos); */'+'\n}\n'
for state in ['MQTT_CLIENT_STATE_CONNECTING','MQTT_CLIENT_STATE_DISCONNECTED','MQTT_CLIENT_STATE_IDLE','MQTT_CLIENT_STATE_PACKET_SENT']:
 body+='{static const MqttClientContext c={.state='+state+',.settings.keepAlive=0};error_t error='+fn+'((MqttClientContext*)&c);\n/*@ assert readonly_'+state+': error==NO_ERROR && c.state=='+state+' && c.settings.keepAlive==0; */}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_misc.c')]=str(view/'mqtt/mqtt_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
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
