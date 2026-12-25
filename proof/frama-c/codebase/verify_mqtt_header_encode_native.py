"""Compare actual packed MQTT header serialization with a byte oracle and metadata overlay."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt__mqtt_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(MqttPacketHeader)==1 && sizeof(MqttPacketType)==4 && sizeof(MqttQosLevel)==4 && sizeof(bool_t)==4 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed packed layout and integer widths");
static unsigned width(size_t length){unsigned n=1;while(length>=128){length/=128;n++;}return n;}
static error_t oracle(uint8_t *bytes,size_t *position,uint32_t type,int32_t dup,uint32_t qos,int32_t retain,size_t length){
 if(length>=268435456)return ERROR_INVALID_LENGTH;
 unsigned count=width(length);if(*position<count+1)return ERROR_BUFFER_OVERFLOW;
 size_t start=*position-count-1;
 bytes[start]=(uint8_t)(((type&15)*16)+(((uint32_t)dup&1)*8)+((qos&3)*2)+((uint32_t)retain&1));
 for(unsigned j=0;j<count;j++){unsigned digit=length%128;length/=128;bytes[start+1+j]=(uint8_t)(digit+(j+1<count?128:0));}
 *position=start;return NO_ERROR;
}
static void store64(uint8_t *b,size_t n){for(unsigned j=0;j<8;j++){b[j]=(uint8_t)(n%256);n/=256;}}
int main(void){
 size_t lengths[]={0,1,127,128,129,16383,16384,16385,2097151,2097152,2097153,268435455,268435456,SIZE_MAX};
 size_t positions[]={0,1,2,3,4,5,8,16};uint8_t output[32],expected[32];unsigned long calls=0;
 for(unsigned flags=0;flags<256;flags++)for(unsigned li=0;li<14;li++)for(unsigned pi=0;pi<8;pi++)for(unsigned offset=0;offset<3;offset++){
  uint32_t type=UINT32_C(0xFFFFFFF0)|(flags>>4),qos=UINT32_C(0xFFFFFFFC)|((flags>>1)&3);int32_t dup=(int32_t)(UINT32_C(0x80000000)|((flags>>3)&1)),retain=(int32_t)(UINT32_C(0xFFFFFFFE)|(flags&1));
  for(unsigned j=0;j<32;j++)output[j]=(uint8_t)(flags+37*j);memcpy(expected,output,32);size_t pos=positions[pi],want=pos;error_t result=oracle(expected+offset,&want,type,dup,qos,retain,lengths[li]);
  assert(mqttSerializeHeader(output+offset,&pos,(MqttPacketType)type,dup,(MqttQosLevel)qos,retain,lengths[li])==result);calls++;assert(pos==want && memcmp(output,expected,32)==0);
 }
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned part=0;part<4;part++)for(unsigned offset=0;offset<3;offset++){
  uint32_t bits=seed*UINT32_C(0x00010001),type=bits,qos=~bits;int32_t dup=(int32_t)(bits^UINT32_C(0x80000000)),retain=(int32_t)(bits>>1);size_t length=bits&((UINT32_C(1)<<(7*(part+1)))-1),pos=12,want=12;
  for(unsigned j=0;j<32;j++)output[j]=(uint8_t)(seed+j);memcpy(expected,output,32);assert(oracle(expected+offset,&want,type,dup,qos,retain,length)==NO_ERROR);
  assert(mqttSerializeHeader(output+offset,&pos,(MqttPacketType)type,dup,(MqttQosLevel)qos,retain,length)==NO_ERROR);calls++;assert(pos==want && memcmp(output,expected,32)==0);
 }
 uint8_t *alias=malloc(32);assert(alias);size_t aliasPositions[]={2,3,4,5,8,9,10,12,16,24,32};
 for(unsigned flags=0;flags<256;flags++)for(unsigned pi=0;pi<11;pi++)for(unsigned li=0;li<14;li++){
  for(unsigned j=0;j<32;j++)alias[j]=(uint8_t)(flags+37*j);size_t *pos=(size_t *)(alias+8);*pos=aliasPositions[pi];memcpy(expected,alias,32);size_t want=*pos;error_t result=oracle(expected,&want,flags>>4,(flags>>3)&1,(flags>>1)&3,flags&1,lengths[li]);if(result==NO_ERROR)store64(expected+8,want);
  assert(mqttSerializeHeader(alias,pos,(MqttPacketType)(flags>>4),(flags>>3)&1,(MqttQosLevel)((flags>>1)&3),flags&1,lengths[li])==result);calls++;assert(*pos==want && memcmp(alias,expected,32)==0);
 }
 free(alias);
 for(uint64_t seed=0;seed<65536;seed++)for(unsigned part=0;part<3;part++){
  size_t oldpos=part==0?seed:part==1?seed*UINT64_C(0x0001000100010001):SIZE_MAX-seed,pos=oldpos;size_t length=part==0?268435456+seed:part==1?SIZE_MAX-seed:(UINT64_C(1)<<63)+seed;
  assert(mqttSerializeHeader(NULL,(size_t *)&pos,(MqttPacketType)UINT32_MAX,INT_MIN,(MqttQosLevel)UINT32_MAX,INT_MAX,length)==ERROR_INVALID_LENGTH && pos==oldpos);calls++;
 }
 for(unsigned li=0;li<12;li++)for(size_t n=0;n<1+width(lengths[li]);n++){
  const size_t pos=n;assert(mqttSerializeHeader(NULL,(size_t *)&pos,MQTT_PACKET_TYPE_PUBLISH,0,MQTT_QOS_LEVEL_0,0,lengths[li])==ERROR_BUFFER_OVERFLOW && pos==n);calls++;
 }
 uint8_t fresh[8];size_t pos=8;assert(mqttSerializeHeader(fresh,&pos,MQTT_PACKET_TYPE_PUBLISH,INT_MIN,MQTT_QOS_LEVEL_0,INT_MAX,0)==NO_ERROR);calls++;assert(pos==6 && fresh[6]==0x31 && fresh[7]==0);
 static const size_t readonlyHuge=SIZE_MAX;assert(mqttSerializeHeader(NULL,(size_t *)&readonlyHuge,MQTT_PACKET_TYPE_PUBLISH,0,MQTT_QOS_LEVEL_0,0,SIZE_MAX)==ERROR_INVALID_LENGTH && readonlyHuge==SIZE_MAX);calls++;
 assert(calls==1108524UL);printf("actual_calls=%lu; byte oracle, exact prefix errors, full-width samples, fresh output and aliased position overlays passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Every wire flag byte with high enum/negative bool bits; all remaining-length thresholds; 65536 repeated-halfword integer patterns over four length partitions and three packed offsets; complete output frames; legal malloc-backed metadata/output aliases with last position-store overlay oracle; full-width invalid-length read-only metadata; short-prefix NULL-buffer errors; fresh output. No payload storage required by this prepend-only function.'});print(text)
