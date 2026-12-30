"""Original-source MQTT transport/cleanup fixtures, retaining each profile's TLS and WebSocket branches."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json'}
for f in ['CloseConnection','ShutdownConnection','SaveSession','Close','Disconnect']:
 wrapper=f in ['Close','Disconnect'];source='mqtt/mqtt_client.c' if wrapper else 'mqtt/mqtt_client_transport.c';profile=run/source.replace('/','__');src=profile/'native-command.txt';config=profile/'config/net_config.h';ws='#define MQTT_CLIENT_WS_SUPPORT ENABLED' in config.read_text();known=[1,2]+([3,4] if ws else []);extra|={src,config};cases=[]
 for protocol in [0,1,2,3,4,5,2147483648,4294967295]:
  if f=='ShutdownConnection' and protocol in known or f=='SaveSession' and protocol==2:continue
  for state in ([0,1,5,7,9,10,4294967295] if f=='Disconnect' else [None]):
   if f=='Disconnect' and state==10 and protocol in known:continue
   cases.append((protocol,state))
 if wrapper:cases.append((None,None))
 for protocol,state in cases:
  tag=str(protocol)+'-'+str(state);d=w/(f+'-'+tag);d.mkdir();c=d/'control.c';body=''
  if protocol is not None:
   if wrapper:body='MqttClientContext c;memset(&c,0xa5,sizeof(c));c.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U;'
   else:body='static const MqttClientContext c={.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U};'
   if wrapper:
    if f=='Disconnect':body+='c.state=(MqttClientState)'+str(state)+'U;'
    if protocol in [1,2]:body+='c.socket=NULL;'
    if protocol==2:body+='c.tlsContext=NULL;'
    if ws and protocol in [3,4]:body+='c.webSocket=NULL;'
    body+='unsigned char expected[sizeof(c)];memcpy(expected,&c,sizeof(c));'
    if f=='Close' or state!=0:body+='MqttClientState disconnected=MQTT_CLIENT_STATE_DISCONNECTED;memcpy(expected+offsetof(MqttClientContext,state),&disconnected,sizeof(disconnected));'
  ctx='NULL' if protocol is None else '(MqttClientContext*)&c';call='mqttClient'+f+'('+ctx+')';expected='ERROR_INVALID_PARAMETER' if protocol is None else 'ERROR_INVALID_PROTOCOL' if f=='ShutdownConnection' or f=='Disconnect' and state==10 else 'ERROR_NOT_CONNECTED' if f=='Disconnect' and state!=0 else 'NO_ERROR'
  body+=(call+';' if f=='CloseConnection' else 'assert('+call+'=='+expected+');')
  if protocol is not None:body+=('assert(memcmp(&c,expected,sizeof(c))==0);' if wrapper else 'assert(c.settings.transportProtocol==(MqttTransportProtocol)'+str(protocol)+'U&&c.state==0&&c.socket==NULL&&c.tlsContext==NULL);')
  sources=[source]+(['mqtt/mqtt_client_transport.c','mqtt/mqtt_client_misc.c'] if wrapper else []);c.write_text(''.join('#include "'+s+'"\n' for s in sources)+'#include <assert.h>\n#include <stddef.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((f,protocol,state,ws,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,protocol,state,ws,d,a in jobs:
  row={'function':'mqttClient'+f,'protocol':protocol,'state':state,'websocket_enabled':ws}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socketClose|socketShutdown|tlsFree|tlsShutdown|tlsSaveSessionState|webSocketClose|webSocketShutdown|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,protocol,state,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'One fixed protocol/state per binary; static read-only transport contexts, writable cleanup contexts with full byte-frame comparison. O3/LTO can eliminate calls; counts source fixtures, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
