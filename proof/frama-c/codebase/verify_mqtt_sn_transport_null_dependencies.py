"""MQTT-SN null-socket error paths using the actual socket helper bodies, with DTLS enabled."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['BroadcastDatagram','SendDatagram','ReceiveDatagram'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);(view/'core').mkdir();fn='mqttSnClient'+args.function;source='mqtt_sn/mqtt_sn_client_transport.c';profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier';broadcast=args.function=='BroadcastDatagram';receive=args.function=='ReceiveDatagram'
req=[r'\valid_read(context)',r'\initialized(&context->socket) && context->socket==\null']
if not broadcast:req+=[r'\initialized(&context->transportProtocol) && context->transportProtocol!=MQTT_SN_TRANSPORT_PROTOCOL_DTLS']
if not receive and not broadcast:req+=[r'\initialized(&context->gwPort)']
if receive:req+=[r'\valid(received)',r'\separated(received,&context->socket,&context->transportProtocol)']
deps='indirect:context,indirect:context->socket'+('' if broadcast else ',indirect:context->transportProtocol')
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+r' assigns \result \from '+deps+';\n'+(r' assigns *received \from indirect:received,indirect:context,indirect:context->transportProtocol;'+'\n'+r' ensures *received==0 && \initialized(received);'+'\n' if receive else '')+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'+r' ensures context->socket==\null;'+'\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client_transport.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"');(view/rel).write_text(s)
# Remove declaration contracts only in the isolated socket header. Selected helper bodies are used.
sh=(r/'core/socket.h').read_text();shclean=re.sub(r'/\*@.*?\*/','/*@ */',sh,flags=re.S);assert v.verify.tokens(sh)==v.verify.tokens(shclean);(view/'core/socket.h').write_text(shclean)
(view/'core/net.h').write_text((r/'core/net.h').read_text().replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"'))
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"\n')
helpers=['socketSetTimeout','socketReceiveFrom'] if receive else ['socketSendTo'];s=(r/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')];prefix=prefix.replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"');body=''
for name in helpers:
 f=next(x for x in inventory.definitions(s) if x['name']==name);body+=s[f['start']:f['end']]+'\n'
helper=view/'socket_helpers.c';helper.write_text(prefix+body);v.write_json(w/'helper-bodies.json',{'source':'core/socket.c','sha256':v.digest(r/'core/socket.c'),'functions':helpers,'exact_executable_body_tokens':True,'isolated_header_annotation_removal_count':len(re.findall(r'/\*@',sh))})
unit=w/'unit.c';unit.write_text('#include "'+str(view/'profile.h')+'"\n#include "'+str(helper)+'"\n#undef TRACE_LEVEL\n#include "'+str(view/source)+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'target_preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
def ass(tag,terms):return ''.join('/*@ assert case_'+tag+'_'+str(i)+': '+x+'; */\n' for i,x in enumerate(terms))
def call(ctx,out='&n',ptr='&data',addr='&addr',port='&port'):
 tail=','+addr+',dp,'+ptr+',size' if broadcast else ','+addr+','+port+','+ptr+',size,'+out+',timeout' if receive else ','+ptr+',size';return 'error_t e='+fn+'('+ctx+tail+');\n'
body='char data;IpAddr addr;uint16_t port;uint16_t dp=(uint16_t)Frama_C_unsigned_int_interval(0,65535);size_t size=(size_t)Frama_C_unsigned_long_long_interval(0,18446744073709551615ULL);systime_t timeout=Frama_C_unsigned_int_interval(0,4294967295U);\n'
for lo,hi in ([(0,4294967295)] if broadcast else [(0,1),(3,2147483647),(2147483648,4294967295)]):
 for nullargs in [False,True]:
  tag=str(lo)+'_'+str(int(nullargs));body+='{MqttSnClientContext c;size_t n;MqttSnTransportProtocol protocol=(MqttSnTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.socket=NULL;'
  if not broadcast:body+='c.transportProtocol=protocol;'
  if not receive and not broadcast:body+='c.gwPort=dp;'
  body+=call('&c',ptr='NULL' if nullargs else '&data',addr='NULL' if nullargs else '&addr',port='NULL' if nullargs else '&port')+ass(tag,['e==ERROR_INVALID_PARAMETER','c.socket==NULL',r'!\initialized(&c.state) && !\initialized(&c.dtlsContext) && !\initialized(&c.gwIpAddr)',r'!\initialized(&data) && !\initialized(&addr) && !\initialized(&port)']+(['n==0',r'\initialized(&n)'] if receive else [r'!\initialized(&n)']))+'}\n'
for proto in ([0,1,2,3,2147483647,2147483648,4294967295] if broadcast else [0,1,3,2147483647,2147483648,4294967295]):
 body+='{static const MqttSnClientContext c={.transportProtocol=(MqttSnTransportProtocol)'+str(proto)+'U,.gwPort=1884};size_t n;'+call('(MqttSnClientContext*)&c')+ass('readonly_'+str(proto),['e==ERROR_INVALID_PARAMETER','c.socket==NULL']+(['n==0'] if receive else []))+'}\n'
if receive:
 for out in ['&c.message.length','&c.message.pos']:
  body+='{MqttSnClientContext c;c.socket=NULL;c.transportProtocol=MQTT_SN_TRANSPORT_PROTOCOL_UDP;'+call('&c',out=out,ptr='(void*)'+out,addr='NULL',port='NULL')+ass('alias_'+out.split('.')[-1],['e==ERROR_INVALID_PARAMETER','*('+out+')==0',r'\initialized('+out+')','c.socket==NULL',r'!\initialized(&c.state)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe','-inline-calls',','.join(helpers)]
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe','-inline-calls',','.join(helpers)];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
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
