"""Validate byte-exact CoAP code/type updates and full-width scalar boundary partitions."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(CoapMessageHeader)==4 && sizeof(size_t)==8 && sizeof(CoapCode)==4 && sizeof(CoapMessageType)==4 && (CoapCode)-1>0 && (CoapMessageType)-1>0,"Reviewed CoAP layout");
static void check(CoapMessage *message,uint32_t value,unsigned type){
 CoapMessage expected;memcpy(&expected,message,sizeof expected);error_t result;
 if(expected.length>=4){if(type)expected.buffer[0]=(uint8_t)((expected.buffer[0]/64)*64+(value%4)*16+expected.buffer[0]%16);else expected.buffer[1]=(uint8_t)(value%256);}
 result=type?coapSetType(message,(CoapMessageType)value):coapSetCode(message,(CoapCode)value);
 assert(result==(expected.length<4?ERROR_INVALID_MESSAGE:NO_ERROR));assert(memcmp(message,&expected,sizeof expected)==0);
}
int main(void){
 unsigned long calls=0;CoapMessage message;const uint32_t high[]={0,UINT32_C(0x80000000),UINT32_C(0xffff0000)};
 for(unsigned type=0;type<2;type++){
  for(uint32_t low=0;low<65536;low++)for(unsigned partition=0;partition<3;partition++)for(unsigned li=0;li<4;li++){
   size_t lengths[]={4,sizeof(message.buffer),((size_t)1)<<32,SIZE_MAX};memset(&message,(low+partition)%256,sizeof message);message.length=lengths[li];message.buffer[0]=(uint8_t)((low>>(li%2?8:0))+85*partition);check(&message,high[partition]|low,type);calls++;
  }
  for(unsigned first=0;first<256;first++)for(unsigned value=0;value<256;value++){
   memset(&message,(first+value)%256,sizeof message);message.length=4;message.buffer[0]=(uint8_t)first;message.buffer[1]=(uint8_t)(255-first);check(&message,value,type);calls++;
  }
  for(unsigned n=0;n<4;n++)for(unsigned first=0;first<256;first++)for(unsigned choice=0;choice<4;choice++){
   uint32_t values[]={0,255,UINT32_C(0x80000000),UINT32_MAX};memset(&message,first,sizeof message);message.length=n;check(&message,values[choice],type);calls++;
  }
  static const CoapMessage readonlyMessages[4]={{.length=0},{.length=1},{.length=2},{.length=3}};
  for(unsigned n=0;n<4;n++){
   CoapMessage unwritten;unwritten.length=n;assert((type?coapSetType(&unwritten,(CoapMessageType)UINT32_MAX):coapSetCode(&unwritten,(CoapCode)UINT32_MAX))==ERROR_INVALID_MESSAGE);calls++;
   assert((type?coapSetType((CoapMessage *)&readonlyMessages[n],(CoapMessageType)UINT32_MAX):coapSetCode((CoapMessage *)&readonlyMessages[n],(CoapCode)UINT32_MAX))==ERROR_INVALID_MESSAGE);calls++;
  }
  CoapMessage mostlyUnwritten;mostlyUnwritten.length=SIZE_MAX;
  if(type){mostlyUnwritten.buffer[0]=255;assert(coapSetType(&mostlyUnwritten,(CoapMessageType)256)==NO_ERROR);assert(mostlyUnwritten.buffer[0]==207);}
  else{assert(coapSetCode(&mostlyUnwritten,(CoapCode)UINT32_MAX)==NO_ERROR);assert(mostlyUnwritten.buffer[1]==255);}
  calls++;
 }
 assert(calls==1712146UL);printf("actual_calls=%lu; arithmetic byte oracle, full enum low parts/high partitions, first-byte/value pairs, short/read-only/unwritten cases and full frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':1712146,'per_function':856073,'scope':'For each setter: all 65536 enum low parts over three uint32 high partitions/four long length patterns (786432), all first-byte/low-value pairs (65536), all short lengths/first bytes/four enum patterns (4096), four unwritten-header and four actual read-only short messages, one minimally initialized success. Arithmetic byte oracle, complete message byte frames for patterned cases, ASan/UBSan.'});print((out/'run.log').read_text())
