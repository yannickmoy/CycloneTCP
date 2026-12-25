"""Validate actual TCP option lookup against a bounded byte parser."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__tcp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/tcp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TcpHeader)==20 && sizeof(TcpOption)==2 && sizeof(size_t)==8 && TCP_MAX_HEADER_LENGTH==60 && TCP_OPTION_END==0 && TCP_OPTION_NOP==1,"Reviewed TCP layout");
static void *oracle(uint8_t *p,size_t n,uint8_t kind){size_t cursor=0;while(cursor<n){unsigned code=p[cursor];if(code==0)return NULL;if(code==1){cursor++;continue;}if(n-cursor<2)return NULL;unsigned span=p[cursor+1];if(span<2 || span>n-cursor)return NULL;if(code==kind)return p+cursor;cursor+=span;}return NULL;}
static void check(uint8_t *storage,size_t offset,unsigned words,uint8_t kind){uint8_t before[80];memcpy(before,storage,80);void *expected=words<5?NULL:oracle(storage+offset+20,words*4-20,kind);assert(tcpGetOption((TcpHeader *)(storage+offset),kind)==expected);assert(memcmp(storage,before,80)==0);}
int main(void){
 unsigned long calls=0;uint8_t storage[80];
 for(unsigned code=0;code<256;code++)for(unsigned kind=0;kind<256;kind++)for(unsigned words=0;words<16;words++)for(unsigned mode=0;mode<4;mode++){
  const size_t offsets[]={0,1,7};const uint8_t sizes[]={0,1,2,255};size_t offset=offsets[code%3];uint8_t *p=storage+offset+20;memset(storage,(code+kind)%256,sizeof storage);storage[offset+12]=(uint8_t)((words<<4)|(code%16));p[0]=(uint8_t)code;p[1]=sizes[mode];p[2]=1;p[3]=3;p[4]=2;p[5]=0;check(storage,offset,words,(uint8_t)kind);calls++;
 }
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned words=0;words<16;words++)for(unsigned choice=0;choice<3;choice++){
  const size_t offsets[]={0,1,7};const uint8_t kinds[]={3,4,5};size_t offset=offsets[choice];uint8_t *p=storage+offset+20;unsigned first=seed%256,second=seed/256;memset(storage,(seed+17)%256,sizeof storage);storage[offset+12]=(uint8_t)((words<<4)|(seed%16));p[0]=3;p[1]=(uint8_t)first;if(first>=2 && first+2<=40){p[first]=4;p[first+1]=(uint8_t)second;}check(storage,offset,words,kinds[choice]);calls++;
 }
 static const uint8_t readonly[60]={[12]=0xf0,[20]=2,[21]=2,[22]=0};assert(tcpGetOption((const TcpHeader *)readonly,2)==(const void *)(readonly+20));calls++;assert(tcpGetOption((const TcpHeader *)readonly,0)==NULL);calls++;
 static const uint8_t shortHeader[20]={[12]=0x40};assert(tcpGetOption((const TcpHeader *)shortHeader,255)==NULL);calls++;
 assert(calls==7340035UL);printf("actual_calls=%lu; bounded TCP byte-parser first-match oracle, full kind pairs/header offsets/length pairs and input frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':7340035,'scope':'Every code/kind pair over all sixteen data-offset values and four first-length patterns (4194304), every length-octet pair over all sixteen offsets and three selectors/alignment choices (3145728), three actual read-only controls. Subtraction-bounded byte-parser first-match oracle and full 80-byte input frames. ASan/UBSan. Retained fully initialized fixed header; no out-of-contract NULL/header-underallocation cases.'});print((out/'run.log').read_text())
