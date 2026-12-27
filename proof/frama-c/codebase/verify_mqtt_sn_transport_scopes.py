"""MQTT-SN transport no-op scopes without disabling DTLS."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['EstablishConnection','ShutdownConnection','SaveSession','CloseConnection'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClient'+args.function;profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier';close=args.function=='CloseConnection';ret='void' if close else 'error_t'
req=[r'\valid_read(&context->transportProtocol) && \initialized(&context->transportProtocol)']
if close:req+=[r'\valid_read(&context->socket) && \initialized(&context->socket) && context->socket==\null',r'context->transportProtocol==MQTT_SN_TRANSPORT_PROTOCOL_DTLS ==> \valid_read(&context->dtlsContext) && \initialized(&context->dtlsContext) && context->dtlsContext==\null']
else:req+=['context->transportProtocol!=MQTT_SN_TRANSPORT_PROTOCOL_DTLS']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+(r' assigns \nothing;' if close else r' assigns \result \from indirect:context,indirect:context->transportProtocol;')+'\n'+('' if close else r' ensures \result==NO_ERROR;'+'\n')+r' ensures context->transportProtocol==\old(context->transportProtocol);'+'\n*/\n'
for rel in ['mqtt_sn/mqtt_sn_client_transport.c','mqtt_sn/mqtt_sn_client_transport.h']:
 old=(r/rel).read_text();s=old;i=s.index(ret+' '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client_transport.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt_sn/mqtt_sn_client_transport.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt_sn/mqtt_sn_client_transport.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
def call(ctx):return ('' if close else 'error_t error=')+fn+'('+ctx+');\n'
def assertions(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=''
for lo,hi in [(0,1),(3,2147483647),(2147483648,4294967295)]+([(2,2)] if close else []):
 tag=str(lo);body+='{MqttSnClientContext c;MqttSnTransportProtocol protocol=(MqttSnTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.transportProtocol=protocol;'
 if close:body+='c.socket=NULL;'+('c.dtlsContext=NULL;' if lo==2 else '')
 body+=call('&c')+assertions('partial_'+tag,(['error==NO_ERROR'] if not close else [])+['c.transportProtocol==protocol',r'!\initialized(&c.state) && !\initialized(&c.timeout) && !\initialized(&c.gwIpAddr)',('c.socket==NULL' if close else r'!\initialized(&c.socket)'),('c.dtlsContext==NULL' if close and lo==2 else r'!\initialized(&c.dtlsContext)')])+'}\n'
for proto in [0,1,3,2147483647,2147483648,4294967295]+([2] if close else []):
 body+='{static const MqttSnClientContext c={.transportProtocol=(MqttSnTransportProtocol)'+str(proto)+'U};'+call('(MqttSnClientContext*)&c')+assertions('readonly_'+str(proto),(['error==NO_ERROR'] if not close else [])+['c.transportProtocol=='+str(proto)+'U','c.socket==NULL && c.dtlsContext==NULL'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(view/'mqtt_sn/mqtt_sn_client_transport.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe']
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe'];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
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
