"""Original-source fixtures for unsupported MQTT transports and missing-handle wait errors."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_transport.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
for f in ['OpenConnection','EstablishConnection','SendData','ReceiveData','WaitForData']:
 cases=[(protocol,nullargs,'unknown') for protocol in [0,5,2147483647,2147483648,4294967295] for nullargs in ([False] if f in ['OpenConnection','WaitForData'] else [False,True])]
 if f=='WaitForData':cases+=[(protocol,False,'empty') for protocol in [2,3,4]]+[(4,False,'nested')]
 if f=='ReceiveData':cases+=[(0,False,'packetLen'),(0,False,'packetPos')]
 for protocol,nullargs,kind in cases:
  tag=str(protocol)+'-'+str(int(nullargs))+'-'+kind;d=w/(f+'-'+tag);d.mkdir();c=d/'control.c';body='char data;IpAddr address;'+('size_t output=0x5aa5;' if f=='ReceiveData' else 'static const size_t output=0x5aa5;')
  if kind=='nested':body+='static const WebSocket ws={.tlsContext=NULL};static const MqttClientContext c={.settings.transportProtocol=MQTT_TRANSPORT_PROTOCOL_WSS,.webSocket=(WebSocket*)&ws};'
  elif kind in ['packetLen','packetPos']:body+='MqttClientContext c;memset(&c,0xa5,sizeof(c));c.settings.transportProtocol=0;'
  else:body+='static const MqttClientContext c={.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U};'
  dat='NULL' if nullargs else '&data';out='&output' if f=='ReceiveData' else 'NULL' if nullargs else '(size_t*)&output';addr='NULL' if nullargs else '&address'
  if kind in ['packetLen','packetPos']:dat='(void*)&c.'+kind;out='&c.'+kind
  tail='' if f=='OpenConnection' else ','+addr+',65535' if f=='EstablishConnection' else ','+dat+',SIZE_MAX,'+out+',0xffffffffU' if f in ['SendData','ReceiveData'] else ',0xffffffffU'
  body+='assert(mqttClient'+f+'((MqttClientContext*)&c'+tail+')=='+('ERROR_FAILURE' if kind in ['empty','nested'] else 'ERROR_INVALID_PROTOCOL')+');assert(c.settings.transportProtocol==(MqttTransportProtocol)'+str(protocol)+'U);'
  if kind in ['packetLen','packetPos']:body+='MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.settings.transportProtocol=0;expected.'+kind+'=0;assert(memcmp(&c,&expected,sizeof(c))==0);'
  else:body+='assert(output=='+('0' if f=='ReceiveData' else '0x5aa5')+');assert(c.state==0&&c.socket==NULL&&c.tlsContext==NULL);'
  if kind=='nested':body+='assert(c.webSocket==&ws&&ws.tlsContext==NULL&&ws.socket==NULL);'
  c.write_text('#include "mqtt/mqtt_client_transport.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((f,protocol,kind,nullargs,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,protocol,kind,nullargs,d,a in jobs:
  row={'function':'mqttClient'+f,'protocol':protocol,'kind':kind,'null_arguments':nullargs}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|netLock|netUnlock|tcpWait)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,protocol,kind,nullargs,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'One fixed protocol/handle case per binary; O3/LTO can eliminate calls. Counts source fixtures, not retained runtime calls. ReceiveData field-alias cases compare complete initialized byte frames.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
