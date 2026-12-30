"""ASan/UBSan IP serialization checks with current-byte aliases and arithmetic OID oracles."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mibs__mib_common.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(Ipv6Addr)==16 && sizeof(size_t)==8 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed layout");
static unsigned long count[4];
static error_t enc(uint8_t *o,size_t cap,size_t *p,uint8_t v){
 size_t n=v<128?1:2;if(*p+n>cap)return ERROR_BUFFER_OVERFLOW;
 if(n==1)o[*p]=v;else{o[*p]=(uint8_t)(128+v/128);o[*p+1]=(uint8_t)(v%128);}*p+=n;return NO_ERROR;
}
static error_t dec(const uint8_t *o,size_t n,size_t *p,uint32_t *v){
 *v=0;if(*p>=n)return ERROR_INSTANCE_NOT_FOUND;if(o[*p]==128)return ERROR_INVALID_SYNTAX;
 for(size_t k=*p;k<n;k++){if(*v>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;*v=*v*128+o[k]%128;if(o[k]<128){*p=k+1;return NO_ERROR;}}return ERROR_INVALID_SYNTAX;
}
static error_t oracle(unsigned mode,uint8_t *o,size_t cap,size_t *p,uint8_t *ip){
 unsigned width=mode<2?4:16;uint8_t snapshot[4];if(mode==0){for(unsigned k=0;k<4;k++)snapshot[k]=ip[k];ip=snapshot;}
 for(unsigned k=0;k<width;k++){error_t e;uint32_t value;
  if(mode%2==0)e=enc(o,cap,p,ip[k]);else{e=dec(o,cap,p,&value);if(!e){if(value>255)return ERROR_INSTANCE_NOT_FOUND;ip[k]=(uint8_t)value;}}if(e)return e;
 }return NO_ERROR;
}
static error_t actual(unsigned mode,uint8_t *o,size_t cap,size_t *p,uint8_t *ip){
 if(mode==0){Ipv4Addr value;memcpy(&value,ip,4);return mibEncodeIpv4Addr(o,cap,p,value);}
 if(mode==1)return mibDecodeIpv4Addr(o,cap,p,(Ipv4Addr *)ip);
 if(mode==2)return mibEncodeIpv6Addr(o,cap,p,(Ipv6Addr *)ip);
 return mibDecodeIpv6Addr(o,cap,p,(Ipv6Addr *)ip);
}
static void check(unsigned mode,unsigned pair,size_t cap,size_t start,unsigned offset,unsigned pattern){
 unsigned width=mode<2?4:16;uint8_t a[64],want[64];for(unsigned k=0;k<64;k++)a[k]=(uint8_t)(pair*17+k*31);uint8_t *o=a+8,*ip=a+offset;
 if(mode%2==0){ip[0]=(uint8_t)(pair/256);ip[1]=(uint8_t)pair;for(unsigned k=2;k<width;k++)ip[k]=(uint8_t)(pair/(k+1)+k*17);}
 else{for(unsigned k=0;k<2*width;k++)o[k]=(uint8_t)(pair/(k+1)+k*17);o[start]=(uint8_t)(pair/256);o[start+1]=(uint8_t)pair;
  if(pattern){unsigned p=(unsigned)start;for(unsigned k=0;k<width;k++){unsigned byte=(pair/(k+1)+k*17)&255;if(pattern==1)byte%=128;if(byte>=128)o[p++]=129;o[p++]=(uint8_t)(byte%128);}}
 }
 memcpy(want,a,64);size_t pos=start,wp=start;error_t expected=oracle(mode,want+8,cap,&wp,want+offset);error_t got=actual(mode,o,cap,&pos,ip);count[mode]++;assert(got==expected && pos==wp && memcmp(a,want,64)==0);
}
int main(void){
 for(unsigned mode=0;mode<4;mode++){
  unsigned width=mode<2?4:16;
  for(unsigned pair=0;pair<65536;pair++)for(size_t n=0;n<2*width+2;n++)for(size_t start=0;start<2;start++)check(mode,pair,n,start,40,0);
  for(unsigned pair=0;pair<65536;pair++)for(unsigned pattern=1;pattern<=2;pattern++)check(mode,pair,2*width+1,1,40,pattern);
  const unsigned offsets[]={8,12,16,24,40};
  for(unsigned pair=0;pair<256;pair++)for(unsigned slot=0;slot<5;slot++)for(size_t cap=0;cap<2*width+2;cap++)for(unsigned pattern=0;pattern<=2;pattern++)check(mode,pair*257,cap,0,offsets[slot],pattern);
  uint8_t *arena=malloc(96),*want=malloc(96);assert(arena && want);
  for(unsigned pattern=0;pattern<256;pattern++)for(size_t cap=0;cap<2*width+2;cap++){
   memset(arena,pattern,96);for(unsigned k=0;k<32;k++)arena[k]=(uint8_t)((pattern+k)%128);size_t *pos=(size_t *)(arena+64);*pos=cap%2;memcpy(want,arena,96);size_t *wp=(size_t *)(want+64);
   error_t expected=oracle(mode,want,cap,wp,want+64),got=actual(mode,arena,cap,pos,arena+64);count[mode]++;assert(got==expected && *pos==*wp && memcmp(arena,want,96)==0);
  }free(arena);free(want);
 }
 Ipv6Addr v6={{0}};const size_t ro=0;
 assert(mibEncodeIpv4Addr(NULL,0,(size_t *)&ro,0)==ERROR_BUFFER_OVERFLOW);count[0]++;
 assert(mibEncodeIpv6Addr(NULL,0,(size_t *)&ro,&v6)==ERROR_BUFFER_OVERFLOW);count[2]++;
 assert(mibDecodeIpv4Addr(NULL,0,(size_t *)&ro,NULL)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 assert(mibDecodeIpv6Addr(NULL,0,(size_t *)&ro,NULL)==ERROR_INSTANCE_NOT_FOUND);count[3]++;
 uint8_t large[]={130,0},malformed[]={128};size_t p=0;
 assert(mibDecodeIpv4Addr(large,2,&p,NULL)==ERROR_INSTANCE_NOT_FOUND && p==2);count[1]++;p=0;
 assert(mibDecodeIpv6Addr(large,2,&p,NULL)==ERROR_INSTANCE_NOT_FOUND && p==2);count[3]++;
 assert(mibDecodeIpv4Addr(malformed,1,(size_t *)&ro,NULL)==ERROR_INVALID_SYNTAX);count[1]++;
 assert(mibDecodeIpv6Addr(malformed,1,(size_t *)&ro,NULL)==ERROR_INVALID_SYNTAX);count[3]++;
 Ipv6Addr partial;partial.b[0]=255;assert(mibEncodeIpv6Addr(NULL,1,(size_t *)&ro,&partial)==ERROR_BUFFER_OVERFLOW);count[2]++;
 const size_t wrap=SIZE_MAX;
 assert(mibEncodeIpv4Addr(NULL,0,(size_t *)&wrap,255)==ERROR_BUFFER_OVERFLOW);count[0]++;
 assert(mibEncodeIpv6Addr(NULL,0,(size_t *)&wrap,&partial)==ERROR_BUFFER_OVERFLOW);count[2]++;
 for(unsigned mode=0;mode<4;mode++)printf("mode=%u actual_calls=%lu\n",mode,count[mode]);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();expected=[1482754,1482755,4726787,4726787]
for k,count in enumerate(expected):assert f'mode={k} actual_calls={count}' in text
v.write_json(w/'result.json',{'actual_calls':sum(expected),'per_function':dict(zip(['mibEncodeIpv4Addr','mibDecodeIpv4Addr','mibEncodeIpv6Addr','mibDecodeIpv6Addr'],expected)),'scope':'Arithmetic OID oracle; IPv4 by-value snapshot and current-byte IPv6/decoder aliases; complete64/96byte frames; output/input and cursor/address overlaps, readonly and unused NULL errors, partial IPv6 input and rejecting wrap. Native evidence, not a general contract proof.'});print(text,flush=True)
