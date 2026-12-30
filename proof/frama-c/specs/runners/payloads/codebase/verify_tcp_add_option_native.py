"""Native TCP option padding/copy oracle, whole-buffer frames, aliases and readonly rejection inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TcpHeader)==20 && sizeof(TcpOption)==2 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed packed layout");
typedef union {TcpHeader header;uint8_t bytes[64];} Packet;
struct __attribute__((packed)) Plus1 {uint8_t lead[1];Packet packet;};
struct __attribute__((packed)) Plus3 {uint8_t lead[3];Packet packet;};
_Static_assert(offsetof(struct Plus1,packet)==1 && offsetof(struct Plus3,packet)==3,"Packed offsets");
static struct {Packet zero;struct Plus1 one;struct Plus3 three;uint8_t guard[4];} storage,expected;
static uint8_t value[255];static unsigned long calls,successes,rejections,alias_calls;
static void check(unsigned offset,unsigned length,unsigned kind,unsigned align,int source_offset){
 memset(&storage,kind*19U+length+7U,sizeof storage);Packet *p=align==0?&storage.zero:align==1?&storage.one.packet:&storage.three.packet;p->header.dataOffset=offset;
 for(unsigned k=0;k<255;k++)value[k]=(uint8_t)(k*31U+kind*7U+1U);
 memcpy(&expected,&storage,sizeof storage);size_t pos=(uint8_t *)p-(uint8_t *)&storage;uint8_t *e=(uint8_t *)&expected+pos;const uint8_t *source=source_offset<0?value:p->bytes+source_offset;
 unsigned total=length+2U;int fits=length<=253U && offset*4U+total<=60U;
 if(fits){assert(offset>=5);unsigned padded=(total+3U)&~3U;unsigned begin=offset*4U,padding=padded-total,dest=begin+padding+2U;if(source_offset>=0 && length>0)assert((unsigned)source_offset+length<=dest || (unsigned)source_offset>=dest+length);
  for(unsigned k=0;k<padding;k++)e[begin+k]=TCP_OPTION_NOP;e[begin+padding]=(uint8_t)kind;e[begin+padding+1]=(uint8_t)total;
  if(length)memcpy(e+dest,source_offset<0?value:e+source_offset,length);
  e[12]=(uint8_t)((e[12]&15U)|(((begin+padded)/4U)<<4));successes++;
 }else rejections++;
 error_t result=tcpAddOption(&p->header,(uint8_t)kind,source,(uint8_t)length);assert(result==(fits?NO_ERROR:ERROR_FAILURE));assert(!memcmp(&storage,&expected,sizeof storage));calls++;if(source_offset>=0)alias_calls++;
}
int main(void){
 for(unsigned offset=0;offset<16;offset++)for(unsigned length=0;length<256;length++){
  if(offset<5 && length<=253 && offset*4+length+2<=60)continue;
  for(unsigned kind=0;kind<256;kind++)for(unsigned align=0;align<3;align++)check(offset,length,kind,align,-1);
 }
 for(unsigned offset=5;offset<15;offset++)for(unsigned length=0;offset*4+length+2<=60;length++)for(unsigned source=0;source<60;source++){
  unsigned total=length+2U,dest=offset*4U+((4-total%4)%4)+2U;
  if(source+length>60 || (length && !(source+length<=dest || source>=dest+length)))continue;
  for(unsigned align=0;align<3;align++)check(offset,length,0xe3,align,(int)source);
 }
 for(unsigned length=254;length<256;length++){assert(tcpAddOption(NULL,255,NULL,(uint8_t)length)==ERROR_FAILURE);calls++;rejections++;}
 static const TcpHeader readonly={.dataOffset=15};assert(tcpAddOption((TcpHeader *)&readonly,0,NULL,0)==ERROR_FAILURE && readonly.dataOffset==15);calls++;rejections++;
 TcpHeader partial;partial.dataOffset=0;assert(tcpAddOption(&partial,0,NULL,59)==ERROR_FAILURE && partial.dataOffset==0);calls++;rejections++;
 printf("actual_calls=%lu; successes=%lu; rejections=%lu; alias_calls=%lu; all byte lengths/kinds,all legal 4bit offsets,packed offsets0/1/3,post-prefix alias oracle,complete frames,partial/readonly/NULL rejection inputs passed\n",calls,successes,rejections,alias_calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(actual_calls|successes|rejections|alias_calls)=(\d+);',text)};assert counts and counts['actual_calls']==counts['successes']+counts['rejections'];v.write_json(w/'result.json',{**counts,'scope':'Original TCP option implementation and libc memcpy, no omitted/trapped functions. Byte-layout oracle writes padding/prefix before reading aliased payload; source/destination payload ranges disjoint. Full storage frames.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
