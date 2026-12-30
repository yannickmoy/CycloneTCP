"""Compare actual DNS encoding and partial writes with a delimiter-based oracle."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dns__dns_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "dns/dns_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed size/index widths");
static unsigned calls;
static size_t reference(const char *src,uint8_t *dest) {
 size_t total=0;
 for(;;) {
  size_t span=strcspn(src,".");
  for(size_t j=0;j<span;j++)dest[total+j+1]=(uint8_t)src[j];
  if(span==0 || span>DNS_LABEL_MAX_SIZE)return 0;
  dest[total]=(uint8_t)span;
  if(src[span]==0){dest[total+span+1]=0;return total+span+2;}
  total+=span+1;src+=span+1;
 }
}
static void check(const char *input) {
 char source[512],saved[512];uint8_t dest[512],expected[512];
 memset(source,0xCC,sizeof source);size_t n=strlen(input);assert(n+2<sizeof source);memcpy(source,input,n+1);memcpy(saved,source,sizeof source);
 memset(dest,0xA5,sizeof dest);memcpy(expected,dest,sizeof dest);
 size_t want=reference(source,expected);
 assert(dnsEncodeName(source,NULL)==want);calls++;
 assert(memcmp(source,saved,sizeof source)==0);
 assert(dnsEncodeName(source,dest)==want);calls++;
 assert(memcmp(source,saved,sizeof source)==0);assert(memcmp(dest,expected,sizeof dest)==0);
}
int main(int argc,char **argv) {
 if(argc==2 && strcmp(argv[1],"overlap")==0) {
  char *data=malloc(3);assert(data);data[0]='a';data[1]=0;data[2]=0;
  (void)dnsEncodeName(data,(uint8_t *)data);free(data);return 0;
 }
 const char alphabet[]={'a','b','.',(char)0x80};char input[512];unsigned combinations=1;
 for(unsigned n=0;n<=8;n++) {
  for(unsigned code=0;code<combinations;code++) {
   unsigned value=code;for(unsigned i=0;i<n;i++){input[i]=alphabet[value%4];value/=4;}input[n]=0;check(input);
  }
  combinations*=4;
 }
 const unsigned lengths[]={0,1,2,62,63,64,65,127,255,256};const unsigned tails[]={0,1,63,64};
 for(unsigned a=0;a<10;a++)for(unsigned byte=0;byte<2;byte++) {
  memset(input,byte?0x80:'a',lengths[a]);input[lengths[a]]=0;check(input);
  for(unsigned z=0;z<4;z++) {
   input[lengths[a]]='.';memset(input+lengths[a]+1,'b',tails[z]);input[lengths[a]+1+tails[z]]=0;check(input);
  }
 }
 for(unsigned byte=0;byte<256;byte++){input[0]=(char)byte;input[1]=0;check(input);}
 unsigned at=0;for(unsigned label=0;label<5;label++){if(label)input[at++]='.';memset(input+at,'a',63);at+=63;}input[at]=0;check(input);
 assert(calls==175476);
 printf("calls=%u; delimiter oracle, partial writes, 63/64-byte label boundaries, all octets and complete source/output frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 bad=[str(out/'control'),'overlap'];v.write_json(out/'overlap-command.json',bad)
 with (out/'overlap.log').open('w') as stream:neg=subprocess.run(bad,stdout=stream,stderr=subprocess.STDOUT)
 log=(out/'overlap.log').read_text();assert neg.returncode!=0 and 'AddressSanitizer: heap-buffer-overflow' in log
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_valid_calls':175476,'overlap_negative_control_calls':1,'overlap_exit_code':neg.returncode,'overlap_asan_heap_buffer_overflow':True,'scope':'Positive cases use separate source/output and worst-case capacity. Negative in-place case initially meets string/initialization/capacity requirements but violates separation; no network reachability claim.'});print((out/'run.log').read_text());print('In-place negative control: expected ASan heap-buffer-overflow reproduced.')
