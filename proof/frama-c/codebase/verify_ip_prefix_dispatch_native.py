"""Exercise actual dual-stack prefix dispatch against a numeric bit oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__ip.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/ip.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(Ipv6Addr)==16,"Reviewed dual-stack profile");
static unsigned long calls;
static unsigned char *bytes(IpAddr *p){return p->length==4?(unsigned char*)&p->ipv4Addr:p->ipv6Addr.b;}
static bool_t oracle(IpAddr *a,IpAddr *b,size_t length){
 if(a->length!=b->length || (a->length!=4 && a->length!=16))return FALSE;
 if(length>a->length*8)return FALSE;
 for(size_t k=0;k<length;k++) {unsigned bit=128U>>(k%8);if((bytes(a)[k/8]/bit)%2!=(bytes(b)[k/8]/bit)%2)return FALSE;}
 return TRUE;
}
static void check(IpAddr *pool,unsigned x,unsigned y,size_t length){
 IpAddr saved[3];memcpy(saved,pool,sizeof(saved));bool_t expected=oracle(&pool[x],&pool[y],length);
 assert(ipCompPrefix(&pool[x],&pool[y],length)==expected);assert(memcmp(saved,pool,sizeof(saved))==0);calls++;
}
int main(void){
 IpAddr pool[3];
 for(unsigned seed=0;seed<256;seed++)for(unsigned family=0;family<2;family++)for(unsigned slot=0;slot<3;slot++)for(unsigned difference=0;difference<4;difference++){
  memset(pool,(unsigned char)seed,sizeof(pool));unsigned other=(slot+1)%3;pool[slot].length=pool[other].length=family?16:4;
  for(unsigned k=0;k<pool[slot].length;k++)bytes(&pool[slot])[k]=bytes(&pool[other])[k]=(unsigned char)(seed+37*k);
  if(difference)bytes(&pool[other])[(difference*5-1)%pool[slot].length]^=(unsigned char)(difference==1?128:difference==2?1:255);
  for(size_t length=0;length<=129;length++)check(pool,slot,other,length);
  check(pool,slot,other,UINT32_MAX);check(pool,slot,other,SIZE_MAX-1);check(pool,slot,other,SIZE_MAX);
  check(pool,slot,slot,0);check(pool,slot,slot,pool[slot].length*8);check(pool,slot,slot,SIZE_MAX);
 }
 for(unsigned family=0;family<2;family++){
  unsigned bits=family?128:32;
  for(unsigned bit=0;bit<bits;bit++)for(unsigned length=0;length<=bits;length++){
   memset(pool,0xA5,sizeof(pool));pool[0].length=pool[1].length=family?16:4;bytes(&pool[1])[bit/8]^=(unsigned char)(128U>>(bit%8));check(pool,0,1,length);
  }
 }
 const size_t tags[]={0,1,4,8,16,17,UINT32_MAX,SIZE_MAX};
 for(unsigned i=0;i<8;i++)for(unsigned j=0;j<8;j++)for(unsigned k=0;k<3;k++){
  memset(pool,0x5A,sizeof(pool));pool[0].length=tags[i];pool[1].length=tags[j];check(pool,0,1,k==0?0:k==1?1:SIZE_MAX);
 }
 IpAddr a,b;a.length=b.length=0;assert(ipCompPrefix(&a,&b,SIZE_MAX)==FALSE);calls++;
 a.length=b.length=16;assert(ipCompPrefix(&a,&b,0)==TRUE);calls++;assert(ipCompPrefix(&a,&b,SIZE_MAX)==FALSE);calls++;
 a.ipv6Addr.b[0]=0;b.ipv6Addr.b[0]=128;assert(ipCompPrefix(&a,&b,1)==FALSE);calls++;
 assert(ipv6CompPrefix(NULL,NULL,0)==TRUE);assert(ipv6CompPrefix(NULL,NULL,SIZE_MAX)==FALSE);
 assert(calls==256UL*2*3*4*136+128*129+32*33+8*8*3+4);
 printf("actual_calls=%lu; helper_null_calls=2; full frames, dual-stack numeric bit oracle and minimal initialization passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4_misc.c','ipv6/ipv6_misc.c','../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'helper_null_calls':2,'scope':'256 byte patterns, both families, three positions, four differences, every length0..129 plus UINT32_MAX/SIZE_MAX bounds and self aliases; every individual bit mismatch; full input frames; eight family tags; minimally initialized IPv6 zero/oversized/one-bit prefixes. Actual dispatcher/comparators/endian and native libc. ASan/UBSan.'});print(text)
