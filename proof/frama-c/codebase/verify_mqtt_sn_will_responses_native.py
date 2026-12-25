"""Check actual MQTT-SN will-response byte parsers with full frames and wrapped length metadata."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
_Static_assert(sizeof(MqttSnWillTopicResp)==1 && sizeof(MqttSnWillMsgResp)==1,"Byte response structures");
static unsigned long long calls;
int main(void) {
 MqttSnMessage message,expected;struct {unsigned before;MqttSnReturnCode code;unsigned after;} output,want;
 size_t capacity=sizeof message.buffer;
 for(unsigned mode=0;mode<2;mode++)for(size_t pos=0;pos<capacity;pos++)for(unsigned byte=0;byte<256;byte++) {
  const size_t lengths[]={pos,pos+1,0,SIZE_MAX,SIZE_MAX-1};
  for(unsigned k=0;k<5;k++) {
   memset(&message,byte,sizeof message);message.pos=pos;message.length=lengths[k];message.buffer[pos]=(uint8_t)byte;memcpy(&expected,&message,sizeof message);
   memset(&output,byte+1,sizeof output);output.before=0x12345678;output.after=0x87654321;output.code=(MqttSnReturnCode)(UINT32_MAX-byte);memcpy(&want,&output,sizeof output);
   if(lengths[k]!=pos)want.code=(MqttSnReturnCode)byte;
   error_t result=mode==0?mqttSnParseWillTopicResp(&message,&output.code):mqttSnParseWillMsgResp(&message,&output.code);calls++;
   assert(result==(lengths[k]==pos?ERROR_INVALID_LENGTH:NO_ERROR));assert(memcmp(&message,&expected,sizeof message)==0);assert(memcmp(&output,&want,sizeof output)==0);
  }
 }
 for(unsigned mode=0;mode<2;mode++)for(size_t pos=0;pos<=capacity;pos++) {
  memset(&message,0x55,sizeof message);message.pos=pos;message.length=pos;memcpy(&expected,&message,sizeof message);
  error_t result=mode==0?mqttSnParseWillTopicResp(&message,NULL):mqttSnParseWillMsgResp(&message,NULL);calls++;assert(result==ERROR_INVALID_LENGTH);
  result=mode==0?mqttSnParseWillTopicResp(&message,&output.code+1):mqttSnParseWillMsgResp(&message,&output.code+1);calls++;assert(result==ERROR_INVALID_LENGTH);
  assert(memcmp(&message,&expected,sizeof message)==0);
 }
 assert(calls==2564*capacity+4);printf("calls=%llu; capacity=%zu; all bytes/positions, wrapped size_t lengths, NULL/one-past error outputs and full frames passed\n",calls,capacity);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
import re
text=(out/'run.log').read_text();m=re.search(r'calls=(\d+); capacity=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'capacity':int(m[2]),'scope':'Actual byte parsers; every byte and buffer position, five declared lengths including underflow and SIZE_MAX; NULL and one-past outputs on every empty position; full message/output frames.'});print(text)
