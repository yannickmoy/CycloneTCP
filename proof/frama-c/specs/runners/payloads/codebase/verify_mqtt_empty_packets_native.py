"""Check actual two-byte MQTT formatters and their zero-length serializer calls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include "mqtt/mqtt_client_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MQTT_MAX_HEADER_SIZE==5 && MQTT_CLIENT_BUFFER_SIZE==1024 && sizeof(MqttPacketHeader)==1,"Reviewed MQTT format");
typedef struct { uint64_t before[2]; MqttClientContext context; uint64_t after[2]; } Embedded;
static MqttClientContext plain,expected;static Embedded embedded,embedded_expected;static unsigned long ping,disconnect,helpers,embedded_calls,partial;
static error_t call(MqttClientContext *context,unsigned which){if(which)return mqttClientFormatDisconnect(context);return mqttClientFormatPingReq(context);}
int main(void){
 for(uint32_t sample=0;sample<65536;sample++)for(unsigned which=0;which<2;which++){
  unsigned char first=which?0xe0:0xc0;
  memset(&plain,sample&255,sizeof plain);memcpy(&expected,&plain,sizeof plain);expected.buffer[3]=first;expected.buffer[4]=0;expected.packet=plain.buffer+3;expected.packetLen=2;assert(call(&plain,which)==NO_ERROR);assert(!memcmp(&plain,&expected,sizeof plain));if(which)disconnect++;else ping++;
  memset(&embedded,(sample>>8)&255,sizeof embedded);memcpy(&embedded_expected,&embedded,sizeof embedded);embedded_expected.context.buffer[3]=first;embedded_expected.context.buffer[4]=0;embedded_expected.context.packet=embedded.context.buffer+3;embedded_expected.context.packetLen=2;assert(call(&embedded.context,which)==NO_ERROR);assert(!memcmp(&embedded,&embedded_expected,sizeof embedded));embedded_calls++;if(which)disconnect++;else ping++;
  uint8_t bytes[32],want[32];memset(bytes,sample&255,sizeof bytes);memcpy(want,bytes,sizeof bytes);unsigned offset=sample&15;want[offset+3]=first;want[offset+4]=0;size_t pos=5;assert(mqttSerializeHeader(bytes+offset,&pos,which?MQTT_PACKET_TYPE_DISCONNECT:MQTT_PACKET_TYPE_PINGREQ,FALSE,MQTT_QOS_LEVEL_0,FALSE,0)==NO_ERROR);assert(pos==3 && !memcmp(bytes,want,sizeof bytes));helpers++;
 }
 for(unsigned which=0;which<2;which++){
  MqttClientContext fresh;unsigned char first=which?0xe0:0xc0;assert(call(&fresh,which)==NO_ERROR);assert(fresh.packet==fresh.buffer+3 && fresh.packetLen==2 && fresh.buffer[3]==first && fresh.buffer[4]==0);if(which)disconnect++;else ping++;partial++;
  uint8_t fresh_bytes[5];size_t pos=5;assert(mqttSerializeHeader(fresh_bytes,&pos,which?MQTT_PACKET_TYPE_DISCONNECT:MQTT_PACKET_TYPE_PINGREQ,FALSE,MQTT_QOS_LEVEL_0,FALSE,0)==NO_ERROR);assert(pos==3 && fresh_bytes[3]==first && fresh_bytes[4]==0);helpers++;partial++;
 }
 printf("ping=%lu; disconnect=%lu; helpers=%lu; embedded=%lu; partial=%lu; actual formatter and serializer bodies, exact wire bytes and pointer/length, all object frames, 16 packed offsets and uninitialized outputs passed\n",ping,disconnect,helpers,embedded_calls,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(ping|disconnect|helpers|embedded|partial)=(\d+);',s)};assert len(counts)==5;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
