"""Original keep-alive handler and no-RTOS clock: wraparound timing and exact frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_misc.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Expected pinned no-RTOS clock
#endif
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
static void oracle(Frame *f,uint32_t now){
 Frame expected;memcpy(&expected,f,sizeof expected);uint32_t due=f->c.keepAliveTimestamp+(uint32_t)f->c.settings.keepAlive*1000u;int active=f->c.state==MQTT_CLIENT_STATE_IDLE||f->c.state==MQTT_CLIENT_STATE_PACKET_SENT;
 if(active&&f->c.settings.keepAlive&&((uint32_t)(now-due)<0x80000000u)){expected.c.buffer[3]=0xc0;expected.c.buffer[4]=0;expected.c.packet=f->c.buffer+3;expected.c.packetLen=2;expected.c.packetPos=0;expected.c.state=MQTT_CLIENT_STATE_SENDING_PACKET;}
 systemTicks=now;assert(mqttClientCheckKeepAlive(&f->c)==NO_ERROR);assert(systemTicks==now&&!memcmp(f,&expected,sizeof expected));
}
int main(void){
 _Static_assert(sizeof(systime_t)==4,"32-bit time");_Static_assert(sizeof(((MqttClientSettings*)0)->keepAlive)==2,"16-bit interval");assert(OS_SYSTICKS_TO_MS(12345)==12345);
 unsigned long regular=0,states=0,partial=0,readonly=0;Frame frame;uint32_t offsets[]={0,1,999,UINT32_MAX,UINT32_MAX-999,0x7fffffffu,0x80000000u,0x80000001u};MqttClientState st[]={MQTT_CLIENT_STATE_IDLE,MQTT_CLIENT_STATE_PACKET_SENT,MQTT_CLIENT_STATE_CONNECTING,MQTT_CLIENT_STATE_SENDING_PACKET};
 for(uint32_t keep=0;keep<65536;keep++)for(unsigned s=0;s<4;s++)for(unsigned n=0;n<8;n++){
  memset(&frame,keep%256,sizeof frame);frame.c.state=st[s];frame.c.settings.keepAlive=keep;frame.c.keepAliveTimestamp=keep*65537u;uint32_t due=frame.c.keepAliveTimestamp+keep*1000u;oracle(&frame,due+offsets[n]);regular++;
 }
 for(uint32_t x=0;x<65536;x++)for(unsigned part=0;part<3;part++)for(unsigned enabled=0;enabled<2;enabled++){
  memset(&frame,x%256,sizeof frame);uint32_t state=part==0?x:part==1?x<<16:x*65537u;frame.c.state=(MqttClientState)state;frame.c.settings.keepAlive=enabled;frame.c.keepAliveTimestamp=UINT32_MAX-500;oracle(&frame,499);states++;
 }
 for(unsigned n=0;n<256;n++){
  {MqttClientContext c;c.state=MQTT_CLIENT_STATE_CONNECTING;systemTicks=n;assert(mqttClientCheckKeepAlive(&c)==NO_ERROR&&c.state==MQTT_CLIENT_STATE_CONNECTING&&systemTicks==n);partial++;}
  for(unsigned s=0;s<2;s++){
   {MqttClientContext c;c.state=st[s];c.settings.keepAlive=0;systemTicks=n;assert(mqttClientCheckKeepAlive(&c)==NO_ERROR&&c.state==st[s]&&systemTicks==n);partial++;}
   for(unsigned expired=0;expired<2;expired++){
    MqttClientContext c;c.state=st[s];c.settings.keepAlive=n+1;c.keepAliveTimestamp=UINT32_MAX-500;uint32_t due=c.keepAliveTimestamp+(n+1)*1000u;uint32_t now=due+(expired?0:UINT32_MAX);systemTicks=now;assert(mqttClientCheckKeepAlive(&c)==NO_ERROR&&systemTicks==now);
    if(expired)assert(c.state==MQTT_CLIENT_STATE_SENDING_PACKET&&c.packet==c.buffer+3&&c.packetLen==2&&c.packetPos==0&&c.buffer[3]==0xc0&&c.buffer[4]==0);else assert(c.state==st[s]);partial++;
   }
  }
 }
 static const MqttClientContext ro[]={{.state=MQTT_CLIENT_STATE_CONNECTING},{.state=MQTT_CLIENT_STATE_IDLE,.settings.keepAlive=0},{.state=MQTT_CLIENT_STATE_PACKET_SENT,.settings.keepAlive=0},{.state=MQTT_CLIENT_STATE_IDLE,.settings.keepAlive=1,.keepAliveTimestamp=0},{.state=MQTT_CLIENT_STATE_PACKET_SENT,.settings.keepAlive=1,.keepAliveTimestamp=0}};
 for(unsigned k=0;k<5;k++)for(unsigned n=0;n<256;n++){systemTicks=n;assert(mqttClientCheckKeepAlive((MqttClientContext*)&ro[k])==NO_ERROR&&systemTicks==n);readonly++;}
 printf("regular=%lu; states=%lu; partial=%lu; readonly=%lu; actual no-RTOS clock and wraparound frames passed\n",regular,states,partial,readonly);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_misc.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-U__linux__','-U__FreeBSD__','-U_WIN32'];a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|states|partial|readonly)=(\d+);',(w/'run.log').read_text())};assert counts==dict(regular=2097152,states=393216,partial=1792,readonly=1280);counts.update(actual_source_bodies=True,omitted_definitions=[],single_thread_no_rtos_clock=True);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
