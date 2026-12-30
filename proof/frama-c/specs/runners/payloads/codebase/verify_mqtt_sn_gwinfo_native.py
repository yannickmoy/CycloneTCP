"""Exercise actual GWINFO extraction with bounded exhaustive byte/position controls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(MqttSnGwInfo)==1 && _Alignof(MqttSnGwInfo)==1 && sizeof(size_t)==8,"Reviewed byte header and 64-bit length");
int main(void) {
 MqttSnMessage message,want;struct {unsigned before;uint8_t id;const uint8_t *address;size_t length;unsigned after;} output,expected;
 size_t capacity=sizeof message.buffer;unsigned long long calls=0,alias_calls=0;
 for(size_t pos=0;pos<capacity;pos++)for(unsigned byte=0;byte<256;byte++)for(unsigned mode=0;mode<2;mode++) {
  const size_t lengths[]={pos,pos+1,0,SIZE_MAX,SIZE_MAX-1};
  for(unsigned k=0;k<5;k++) {
   memset(&message,byte,sizeof message);message.pos=pos;message.length=lengths[k];message.buffer[pos]=(uint8_t)byte;memcpy(&want,&message,sizeof message);
   memset(&output,0x55,sizeof output);output.before=0x12345678;output.id=(uint8_t)(255-byte);output.address=NULL;output.length=42;output.after=0x87654321;memcpy(&expected,&output,sizeof output);
   if(lengths[k]!=pos) {
    __uint128_t wide=(__uint128_t)lengths[k]+((__uint128_t)1<<64)-pos;
    size_t n=(size_t)(wide & UINT64_MAX),payload=n-1;
    expected.address=&message.buffer[pos+1];
    if(mode==0){expected.id=(uint8_t)byte;expected.length=payload;}else want.pos=payload;
   }
   uint8_t *id=mode==0?&output.id:&message.buffer[pos];size_t *length=mode==0?&output.length:&message.pos;
   error_t result=mqttSnParseGwInfo(&message,id,&output.address,length);calls++;if(mode)alias_calls++;
   assert(result==(lengths[k]==pos?ERROR_INVALID_LENGTH:NO_ERROR));assert(memcmp(&message,&want,sizeof message)==0);assert(memcmp(&output,&expected,sizeof output)==0);
  }
 }
 for(size_t pos=0;pos<=capacity;pos++) {
  memset(&message,0x55,sizeof message);message.pos=pos;message.length=pos;memcpy(&want,&message,sizeof message);
  assert(mqttSnParseGwInfo(&message,NULL,NULL,NULL)==ERROR_INVALID_LENGTH);calls++;
  assert(mqttSnParseGwInfo(&message,&output.id+1,&output.address+1,&output.length+1)==ERROR_INVALID_LENGTH);calls++;
  assert(memcmp(&message,&want,sizeof message)==0);
 }
 assert(calls==2562*capacity+2 && alias_calls==1280*capacity);printf("actual_calls=%llu; alias_calls=%llu; capacity=%zu; widened length oracle, exact pointers and complete frames passed\n",calls,alias_calls,capacity);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); alias_calls=(\d+); capacity=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'alias_calls':int(m[2]),'capacity':int(m[3]),'scope':'Actual one-byte header parser. Every readable position and byte, five declared lengths including unsigned wrap, separate outputs and ID/position aliases. Empty NULL/one-past outputs through final endpoint. Widened arithmetic oracle; exact address and complete object frames. Returned address length is metadata, not a readable-payload guarantee.'});print(text)
