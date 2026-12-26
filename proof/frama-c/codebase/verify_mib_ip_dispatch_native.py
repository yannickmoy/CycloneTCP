"""Check actual IP dispatch bodies using arithmetic OID oracles and ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mibs__mib_common.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(Ipv6Addr)==16 && sizeof(size_t)==8 && sizeof(IpAddr)==24 && offsetof(IpAddr,ipv4Addr)==8 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed layout");
static unsigned long count[2];
static error_t enc(uint8_t *o,size_t cap,size_t *p,uint8_t v){
 size_t n=v<128?1:2;if(*p+n>cap)return ERROR_BUFFER_OVERFLOW;
 if(n==1)o[*p]=v;else{o[*p]=(uint8_t)(128+v/128);o[*p+1]=(uint8_t)(v%128);}*p+=n;return NO_ERROR;
}
static error_t dec(const uint8_t *o,size_t n,size_t *p,uint32_t *v){
 *v=0;if(*p>=n)return ERROR_INSTANCE_NOT_FOUND;if(o[*p]==128)return ERROR_INVALID_SYNTAX;
 for(size_t k=*p;k<n;k++){if(*v>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;*v=*v*128+o[k]%128;if(o[k]<128){*p=k+1;return NO_ERROR;}}return ERROR_INVALID_SYNTAX;
}
static error_t oracle(unsigned mode,uint8_t *o,size_t cap,size_t *p,IpAddr *ip){
 error_t e;uint32_t t,n,value;
 if(mode==0){
  size_t width=ip->length==4?4:ip->length==16?16:0;
  e=enc(o,cap,p,width==4?1:width==16?2:0);if(e)return e;
  e=enc(o,cap,p,(uint8_t)width);if(e || !width)return e;
  uint8_t snapshot[4];const uint8_t *bytes=(const uint8_t *)&ip->ipv6Addr;
  if(width==4){memcpy(snapshot,&ip->ipv4Addr,4);bytes=snapshot;}
  for(size_t k=0;k<width;k++){e=enc(o,cap,p,bytes[k]);if(e)return e;}return NO_ERROR;
 }
 e=dec(o,cap,p,&t);if(e)return e;e=dec(o,cap,p,&n);if(e)return e;
 if(t==0 && n==0){*ip=IP_ADDR_ANY;return NO_ERROR;}
 unsigned width=(t==1 && n==4)?4:(t==2 && n==16)?16:0;
 if(!width)return ERROR_INSTANCE_NOT_FOUND;
 ip->length=width;uint8_t *bytes=(uint8_t *)&ip->ipv6Addr;
 for(unsigned k=0;k<width;k++){e=dec(o,cap,p,&value);if(e)return e;if(value>255)return ERROR_INSTANCE_NOT_FOUND;bytes[k]=(uint8_t)value;}return NO_ERROR;
}
static void check(unsigned mode,unsigned pair,size_t cap,size_t start,unsigned offset,unsigned kind,unsigned alias){
 unsigned char *a=malloc(192),*want=malloc(192);assert(a && want);
 for(unsigned k=0;k<192;k++)a[k]=(uint8_t)(pair*17+k*31);
 uint8_t *o=a;IpAddr *ip=(IpAddr *)(a+offset);size_t pos=start;size_t *p=alias?&ip->length:&pos;
 if(mode==0){const size_t lens[]={0,4,16,SIZE_MAX,3};ip->length=lens[kind%5];uint8_t *bytes=(uint8_t *)&ip->ipv6Addr;bytes[0]=(uint8_t)(pair/256);bytes[1]=(uint8_t)pair;for(unsigned k=2;k<16;k++)bytes[k]=(uint8_t)(pair/(k+1)+k*17);}
 else{
  o[start]=(uint8_t)(pair/256);o[start+1]=(uint8_t)pair;
  if(kind){unsigned width=kind<=2?4:16;size_t q=start;o[q++]=width==4?1:2;o[q++]=(uint8_t)width;for(unsigned k=0;k<width;k++){unsigned byte=(pair/(k+1)+k*17)&255;if(kind%2)byte%=128;if(byte>=128)o[q++]=129;o[q++]=(uint8_t)(byte%128);}}
 }
 if(alias)*p=start;
 memcpy(want,a,192);size_t wpval=pos;size_t *wp=alias?&((IpAddr *)(want+offset))->length:&wpval;
 error_t expected=oracle(mode,want,cap,wp,(IpAddr *)(want+offset));error_t got=mode?mibDecodeIpAddr(o,cap,p,ip):mibEncodeIpAddr(o,cap,p,ip);count[mode]++;
 if(got!=expected || *p!=*wp || memcmp(a,want,192)){fprintf(stderr,"mismatch mode=%u pair=%u cap=%zu start=%zu offset=%u kind=%u alias=%u got=%d expected=%d\n",mode,pair,cap,start,offset,kind,alias,got,expected);abort();}
 free(a);free(want);
}
int main(void){
 for(unsigned pair=0;pair<65536;pair++){
  for(unsigned kind=0;kind<5;kind++)for(size_t cap=0;cap<36;cap++)check(0,pair,cap,0,64,kind,0);
  for(size_t cap=0;cap<36;cap++)check(1,pair,cap,0,64,0,0);
  for(unsigned kind=1;kind<=4;kind++)check(1,pair,36,0,64,kind,0);
 }
 const unsigned offsets[]={0,8,16,24,64,128};
 for(unsigned mode=0;mode<2;mode++)for(unsigned pair=0;pair<256;pair++)for(unsigned slot=0;slot<6;slot++)for(unsigned kind=0;kind<5;kind++)for(size_t cap=0;cap<38;cap++)check(mode,pair*257,cap,1,offsets[slot],kind,0);
 const size_t starts[]={0,1,4,16};
 for(unsigned mode=0;mode<2;mode++)for(unsigned pair=0;pair<256;pair++)for(unsigned s=0;s<4;s++)for(unsigned kind=0;kind<5;kind++)for(size_t cap=0;cap<54;cap++)check(mode,pair*257,cap,starts[s],128,kind,1);
 const size_t ro=0,high=SIZE_MAX;IpAddr partial;const size_t lens[]={0,4,16,SIZE_MAX};
 for(unsigned k=0;k<4;k++){partial.length=lens[k];assert(mibEncodeIpAddr(NULL,0,(size_t *)&ro,&partial)==ERROR_BUFFER_OVERFLOW);count[0]++;}
 assert(mibEncodeIpAddr(NULL,0,(size_t *)&ro,&IP_ADDR_ANY)==ERROR_BUFFER_OVERFLOW);count[0]++;
 assert(mibDecodeIpAddr(NULL,0,(size_t *)&ro,NULL)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 assert(mibDecodeIpAddr(NULL,SIZE_MAX,(size_t *)&high,NULL)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 assert(mibDecodeIpAddr(NULL,0,(size_t *)&IP_ADDR_ANY.length,(IpAddr *)&IP_ADDR_ANY)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 assert(mibDecodeIpAddr((const uint8_t *)&IP_ADDR_ANY,0,(size_t *)&ro,(IpAddr *)&IP_ADDR_ANY)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 uint8_t bytes[8];size_t pos=0;memset(bytes,0xa5,sizeof(bytes));assert(mibEncodeIpAddr(bytes,2,&pos,&IP_ADDR_ANY)==NO_ERROR && pos==2 && bytes[0]==0 && bytes[1]==0 && bytes[2]==0xa5);count[0]++;
 partial.length=3;pos=3;assert(mibEncodeIpAddr(bytes,5,&partial.length,&partial)==NO_ERROR && partial.length==5 && bytes[3]==0 && bytes[4]==0);count[0]++;
 partial.length=SIZE_MAX;pos=0;assert(mibEncodeIpAddr((uint8_t *)&partial.length,2,&pos,&partial)==NO_ERROR && pos==2 && ((uint8_t *)&partial.length)[0]==0 && ((uint8_t *)&partial.length)[1]==0);count[0]++;
 const uint8_t invalid[]={3,0},malformed[]={128},unknown[]={0,0};pos=0;
 assert(mibDecodeIpAddr(invalid,2,&pos,NULL)==ERROR_INSTANCE_NOT_FOUND && pos==2);count[1]++;
 assert(mibDecodeIpAddr(malformed,1,(size_t *)&ro,NULL)==ERROR_INVALID_SYNTAX);count[1]++;
 pos=0;assert(mibDecodeIpAddr(unknown,2,&pos,&partial)==NO_ERROR && pos==2 && !memcmp(&partial,&IP_ADDR_ANY,sizeof(partial)));count[1]++;
 for(unsigned mode=0;mode<2;mode++)printf("mode=%u actual_calls=%lu\n",mode,count[mode]);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','core/ip.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();expected=[65536*180+256*6*5*38+256*4*5*54+8,65536*40+256*6*5*38+256*4*5*54+7]
for k,count in enumerate(expected):assert f'mode={k} actual_calls={count}' in text
v.write_json(w/'result.json',{'actual_calls':sum(expected),'per_function':dict(zip(['mibEncodeIpAddr','mibDecodeIpAddr'],expected)),'scope':'Arithmetic OID oracle; branch selected before header writes; IPv4 snapshot after prefix; current-byte IPv6/decoder aliases; complete192byte frames; address/output and cursor/address overlaps, readonly and unused NULL errors, partial input and actual IP_ADDR_ANY. Native evidence, not a general contract proof.'});print(text,flush=True)
