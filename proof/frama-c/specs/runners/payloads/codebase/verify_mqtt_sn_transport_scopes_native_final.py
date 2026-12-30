"""Original transport bodies with read-only and partially initialized no-op callers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';jobs=[]
for f in ['EstablishConnection','ShutdownConnection','SaveSession','CloseConnection']:
 for proto in [0,1,3,2147483647,2147483648,4294967295]+([2] if f=='CloseConnection' else []):
  close=f=='CloseConnection';d=w/(f+'-'+str(proto));d.mkdir();src=d/'entry.c';body='static const MqttSnClientContext readonly={.transportProtocol=(MqttSnTransportProtocol)'+str(proto)+'U};MqttSnClientContext partial;partial.transportProtocol=(MqttSnTransportProtocol)'+str(proto)+'U;'
  if close:body+='partial.socket=NULL;'+('partial.dtlsContext=NULL;' if proto==2 else '')
  for ctx in ['(MqttSnClientContext*)&readonly']+([] if close else ['&partial']):
   call='mqttSnClient'+f+'('+ctx+')';body+=(call+';' if close else 'assert('+call+'==NO_ERROR);')
  body+='assert(readonly.transportProtocol==(MqttSnTransportProtocol)'+str(proto)+'U&&partial.transportProtocol==(MqttSnTransportProtocol)'+str(proto)+'U);'
  if close:body+='assert(partial.socket==NULL);'+('assert(partial.dtlsContext==NULL);' if proto==2 else '')
  src.write_text('#include "mqtt_sn/mqtt_sn_client_transport.c"\n#include <assert.h>\n_Static_assert(sizeof(MqttSnTransportProtocol)==4 && MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED,"profile");\nint main(void){'+body+'return 0;}\n');a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'native')];jobs.append((f,proto,d,a))
extra={native,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'}|set(w.rglob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,proto,d,a in jobs:
  row={'function':'mqttSnClient'+f,'protocol':proto}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'native')],d,'run');v.command_run(['nm','-u',str(d/'native')],d,'undefined');assert not re.search(r'\b(tls\w+|socket\w+)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,proto,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixtures':len(results),'source_calls':sum(1 if x['function']=='mqttSnClientCloseConnection' else 2 for x in results),'helper_replacements':False,'scope':'Original bodies included, O3/LTO static profile specialization; read-only contexts for every function; partial contexts additionally for the three returning helpers. Source calls may be optimized away. ASan/UBSan do not detect all uninitialized reads.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
