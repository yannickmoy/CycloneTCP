"""Exhaust all packet IDs against original four-byte formatters and serializers."""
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
static MqttClientContext plain,expected;static Embedded embedded,want;static unsigned long regular,embedded_calls,partial,headers,shorts;
static error_t call(MqttClientContext *c,unsigned which,uint16_t id){switch(which){case 0:return mqttClientFormatPubAck(c,id);case 1:return mqttClientFormatPubRec(c,id);case 2:return mqttClientFormatPubRel(c,id);default:return mqttClientFormatPubComp(c,id);}}
int main(void){
 const unsigned char flags[]={0x40,0x50,0x62,0x70};
 for(uint32_t id=0;id<65536;id++)for(unsigned which=0;which<4;which++){
  memset(&plain,id%256,sizeof plain);memcpy(&expected,&plain,sizeof plain);expected.buffer[3]=flags[which];expected.buffer[4]=2;expected.buffer[5]=id/256;expected.buffer[6]=id%256;expected.packet=plain.buffer+3;expected.packetLen=4;
  assert(call(&plain,which,id)==NO_ERROR);assert(!memcmp(&plain,&expected,sizeof plain));regular++;
  memset(&embedded,id/256,sizeof embedded);memcpy(&want,&embedded,sizeof embedded);want.context.buffer[3]=flags[which];want.context.buffer[4]=2;want.context.buffer[5]=id/256;want.context.buffer[6]=id%256;want.context.packet=embedded.context.buffer+3;want.context.packetLen=4;
  assert(call(&embedded.context,which,id)==NO_ERROR);assert(!memcmp(&embedded,&want,sizeof embedded));embedded_calls++;
  MqttClientContext fresh;assert(call(&fresh,which,id)==NO_ERROR);assert(fresh.packet==fresh.buffer+3&&fresh.packetLen==4&&fresh.buffer[3]==flags[which]&&fresh.buffer[4]==2&&fresh.buffer[5]==id/256&&fresh.buffer[6]==id%256);partial++;
 }
 for(uint32_t id=0;id<65536;id++)for(unsigned offset=0;offset<16;offset++){
  uint8_t bytes[32],expected_bytes[32];memset(bytes,id%256,sizeof bytes);memcpy(expected_bytes,bytes,sizeof bytes);expected_bytes[offset+5]=id/256;expected_bytes[offset+6]=id%256;size_t pos=5;
  assert(mqttSerializeShort(bytes+offset,7,&pos,id)==NO_ERROR);assert(pos==7&&!memcmp(bytes,expected_bytes,sizeof bytes));shorts++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned offset=0;offset<16;offset++)for(unsigned which=0;which<4;which++){
  uint8_t bytes[32],expected_bytes[32];memset(bytes,seed,sizeof bytes);memcpy(expected_bytes,bytes,sizeof bytes);expected_bytes[offset+3]=flags[which];expected_bytes[offset+4]=2;size_t pos=5;
  assert(mqttSerializeHeader(bytes+offset,&pos,(MqttPacketType)(4+which),FALSE,which==2?MQTT_QOS_LEVEL_1:MQTT_QOS_LEVEL_0,FALSE,2)==NO_ERROR);assert(pos==3&&!memcmp(bytes,expected_bytes,sizeof bytes));headers++;
 }
 printf("regular=%lu; embedded=%lu; partial=%lu; headers=%lu; shorts=%lu; all packet IDs, four original formatters, exact wire bytes and complete initialized frames passed\n",regular,embedded_calls,partial,headers,shorts);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|embedded|partial|headers|shorts)=(\d+);',(w/'run.log').read_text())};assert len(counts)==5;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
