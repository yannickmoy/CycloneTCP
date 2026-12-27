"""Original-source MQTT rejected input fixtures with full frame and packet-byte oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
cases=[('receive',x) for x in [0,2,3,2147483648,4294967295]]+[('dispatch',x) for x in [0,1]]+[('publish',x) for x in [0,1,2]]+[('publish-bad',x) for x in [3,2147483648,4294967295]]
for mode,param in cases:
 d=w/(mode+'-'+str(param));d.mkdir();c=d/'control.c';body='size_t cases=0;'
 if mode=='receive':
  body+='size_t lengths[]={0,1,2,16,SIZE_MAX},positions[]={0,1,2,16,SIZE_MAX};for(size_t li=0;li<5;li++){for(size_t pi=0;pi<5;pi++){size_t len=lengths[li],pos=positions[pi];if(len && pos<len && pos>16)continue;uint8_t bytes[16],before[16];memset(bytes,0x5a,sizeof(bytes));memcpy(before,bytes,sizeof(bytes));MqttClientContext c;memset(&c,0xa5,sizeof(c));c.packet=bytes;c.packetPos=pos;c.packetLen=len;c.settings.transportProtocol=(MqttTransportProtocol)'+str(param)+'U;error_t e=mqttClientReceivePacket(&c);assert(e==(len && pos>=len?NO_ERROR:ERROR_INVALID_PROTOCOL));MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.packet=bytes;expected.packetPos=pos;expected.packetLen=len;expected.settings.transportProtocol=(MqttTransportProtocol)'+str(param)+'U;assert(memcmp(&c,&expected,sizeof(c))==0);assert(memcmp(bytes,before,sizeof(bytes))==0);cases++;}}'
  expected=25
 elif mode=='dispatch':
  body+='for(unsigned byte=0;byte<256;byte++){uint8_t data=(uint8_t)byte;MqttClientContext c;memset(&c,0xa5,sizeof(c));c.packet='+('NULL' if param==0 else '&data')+';c.packetLen='+str(param)+';error_t e=mqttClientProcessPacket(&c);assert(e==ERROR_INVALID_LENGTH);MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.packet='+('NULL' if param==0 else '&data')+';expected.packetLen='+str(param)+';expected.packetPos=0;assert(memcmp(&c,&expected,sizeof(c))==0);assert(data==byte);cases++;}'
  expected=256
 elif mode=='publish':
  body+='for(size_t pos=0;pos<6;pos++){for(unsigned byte=0;byte<256;byte++){uint8_t bytes[8],before[8];memset(bytes,0x5a,sizeof(bytes));bytes[pos]=0;bytes[pos+1]=(uint8_t)byte;memcpy(before,bytes,sizeof(bytes));MqttClientContext c;memset(&c,0xa5,sizeof(c));c.packet=bytes;c.packetPos=pos;c.packetLen=pos+2;error_t e=mqttClientProcessPublish(&c,-1,(MqttQosLevel)'+str(param)+',INT_MAX,SIZE_MAX);assert(e==(byte?ERROR_BUFFER_OVERFLOW:ERROR_INVALID_PACKET));MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.packet=bytes;expected.packetPos=pos+(byte?0:2);expected.packetLen=pos+2;assert(memcmp(&c,&expected,sizeof(c))==0);assert(memcmp(bytes,before,sizeof(bytes))==0);cases++;}}'
  body+='size_t ps[]={0,1,5,SIZE_MAX-2};for(size_t i=0;i<4;i++){for(size_t j=0;j<2;j++){MqttClientContext c;memset(&c,0xa5,sizeof(c));c.packet=NULL;c.packetPos=ps[i];c.packetLen=ps[i]+j;error_t e=mqttClientProcessPublish(&c,INT_MIN,(MqttQosLevel)'+str(param)+',-1,SIZE_MAX);assert(e==ERROR_BUFFER_OVERFLOW);MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.packet=NULL;expected.packetPos=ps[i];expected.packetLen=ps[i]+j;assert(memcmp(&c,&expected,sizeof(c))==0);cases++;}}'
  expected=1544
 else:
  body+='assert(mqttClientProcessPublish(NULL,INT_MIN,(MqttQosLevel)'+str(param)+'U,INT_MAX,SIZE_MAX)==ERROR_INVALID_PACKET);cases++;';expected=1
 body+='assert(cases=='+str(expected)+');'
 c.write_text('#include "mqtt/mqtt_client_packet.c"\n#include "mqtt/mqtt_client_misc.c"\n#include "mqtt/mqtt_client_transport.c"\n#include <assert.h>\n#include <limits.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((mode,param,expected,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for mode,param,count,d,a in jobs:
  row={'mode':mode,'parameter':param,'source_cases':count}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(mode,param,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_case_count':sum(x['source_cases'] for x in results),'original_target_bodies':True,'helper_replacements':False,'scope':'Thirteen binaries with independent complete context frames and packet byte preservation. Includes one-past-end pointer on error receives, SIZE_MAX scalar boundaries, all one-byte fixed headers and 0..255 topic lengths. O3/LTO can eliminate calls; counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
