"""Original CONNECT formatter and callback wrapper native cases; independent wire/frame and forwarding oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json'}
for size in [1024,1,10]:
 d=w/('format-'+str(size));d.mkdir();c=d/'control.c';profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';extra|={src,profile/'config/net_config.h'}
 body=r'''size_t cases=0;uint32_t high[]={2147483647U,2147483648U,4294967294U,4294967295U};int cleans[]={-1,0,1};for(unsigned vi=0;vi<65540;vi++){uint32_t version=vi<65536?vi:high[vi-65536];if(MQTT_CLIENT_BUFFER_SIZE>=11 && (version==3 || version==4))continue;for(unsigned ci=0;ci<3;ci++){MqttClientContext c;memset(&c,0xa5,sizeof(c));c.settings.version=(MqttVersion)version;error_t e=mqttClientFormatConnect(&c,cleans[ci]);assert(e==((version==3 || version==4)?ERROR_BUFFER_OVERFLOW:ERROR_INVALID_VERSION));MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.settings.version=(MqttVersion)version;assert(memcmp(&c,&expected,sizeof(c))==0);cases++;}}
#if MQTT_CLIENT_BUFFER_SIZE==1024
for(unsigned version=3;version<=4;version++){for(unsigned id=0;id<2;id++){for(unsigned keep=0;keep<65536;keep++){for(unsigned ci=0;ci<3;ci++){MqttClientContext c;memset(&c,0xa5,sizeof(c));memset(&c.settings,0,sizeof(c.settings));c.settings.version=(MqttVersion)version;c.settings.keepAlive=(uint16_t)keep;if(id)c.settings.clientId[0]='X';error_t e=mqttClientFormatConnect(&c,cleans[ci]);assert(e==NO_ERROR);MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));memset(&expected.settings,0,sizeof(expected.settings));expected.settings.version=(MqttVersion)version;expected.settings.keepAlive=(uint16_t)keep;if(id)expected.settings.clientId[0]='X';const char *name=version==3?"MQIsdp":"MQTT";size_t nameLen=version==3?6:4,j=5;expected.buffer[j++]=0;expected.buffer[j++]=(uint8_t)nameLen;for(size_t k=0;k<nameLen;k++)expected.buffer[j++]=(uint8_t)name[k];expected.buffer[j++]=(uint8_t)version;expected.buffer[j++]=(cleans[ci] || !id)?2:0;expected.buffer[j++]=(uint8_t)(keep>>8);expected.buffer[j++]=(uint8_t)keep;expected.buffer[j++]=0;expected.buffer[j++]=(uint8_t)id;if(id)expected.buffer[j++]='X';expected.buffer[3]=0x10;expected.buffer[4]=(uint8_t)(j-5);expected.packet=c.buffer+3;expected.packetLen=j-3;assert(memcmp(&c,&expected,sizeof(c))==0);cases++;}}}}
assert(cases==983046);
#else
assert(cases==196620);
#endif
'''
 c.write_text('#include "mqtt/mqtt_client_packet.c"\n#include "mqtt/mqtt_client_misc.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-DMQTT_CLIENT_BUFFER_SIZE='+str(size),'-O2','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append(('format',size,983046 if size==1024 else 196620,d,a));extra.add(c)
d=w/'callback';d.mkdir();c=d/'control.c';profile=run/'mqtt__mqtt_client_transport.c';src=profile/'native-command.txt';extra|={src,profile/'config/net_config.h'};c.write_text(r'''#include "mqtt/mqtt_client_transport.c"
#include <assert.h>
static MqttClientContext *seenContext;
static TlsContext *seenTls;
static unsigned count;
static error_t nextResult;
static error_t record(MqttClientContext *context,TlsContext *tls){seenContext=context;seenTls=tls;count++;return nextResult;}
int main(void){static const MqttClientContext c={.callbacks={.tlsInitCallback=record}};static const WebSocket ws={.tlsInitParam=(void*)&c};TlsContext tls;TlsContext *args[]={NULL,&tls,(TlsContext*)&c};uint32_t high[]={2147483647U,2147483648U,4294967294U,4294967295U};size_t cases=0;for(unsigned n=0;n<65540;n++){for(unsigned i=0;i<3;i++){nextResult=(error_t)(n<65536?n:high[n-65536]);count=0;seenContext=NULL;seenTls=NULL;error_t e=mqttClientWebSocketTlsInitCallback((WebSocket*)&ws,args[i]);assert(e==nextResult);assert(count==1);assert(seenContext==(MqttClientContext*)&c && seenTls==args[i]);static const MqttClientContext expected={.callbacks={.tlsInitCallback=record}};static const WebSocket expectedWs={.tlsInitParam=(void*)&c};assert(memcmp(&c,&expected,sizeof(c))==0);assert(memcmp(&ws,&expectedWs,sizeof(ws))==0);cases++;}}assert(cases==196620);return 0;}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O2','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append(('callback',None,196620,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for mode,size,count,d,a in jobs:
  row={'mode':mode,'buffer':size,'source_cases':count}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_case_count':sum(x['source_cases'] for x in results),'original_target_bodies':True,'helper_replacements':False,'callback_fixture':'Actual observation callback only records arguments/count and returns configured value; not an implementation or proof of a real application TLS hook.','scope':'Original formatter with independent complete-byte frames and minimal CONNECT wire oracle; original wrapper with NULL/object/alias TLS argument and read-only input frames. Counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
