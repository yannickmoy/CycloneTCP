"""ASan/UBSan MAC/physical-address checks including current-byte aliases and partial/error effects."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mibs__mib_common.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(sizeof(MacAddr)==6 && sizeof(size_t)==8,"Reviewed machine profile");
static unsigned long count[4];
static error_t enc(uint8_t *o,size_t cap,size_t *p,uint8_t v){
 size_t n=v<128?1:2;if(*p+n>cap)return ERROR_BUFFER_OVERFLOW;
 if(n==1)o[*p]=v;else{o[*p]=(uint8_t)(128+v/128);o[*p+1]=(uint8_t)(v%128);}*p+=n;return NO_ERROR;
}
static error_t dec(const uint8_t *o,size_t n,size_t *p,uint32_t *v){
 *v=0;if(*p>=n)return ERROR_INSTANCE_NOT_FOUND;if(o[*p]==128)return ERROR_INVALID_SYNTAX;
 for(size_t k=*p;k<n;k++){if(*v>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;*v=*v*128+o[k]%128;if(o[k]<128){*p=k+1;return NO_ERROR;}}return ERROR_INVALID_SYNTAX;
}
static error_t oracle(unsigned mode,uint8_t *o,size_t cap,size_t *p,uint8_t *mac){
 error_t e;uint32_t v;
 if(mode>=2){e=(mode==2)?enc(o,cap,p,6):dec(o,cap,p,&v);if(e)return e;if(mode==3 && v!=6)return ERROR_INSTANCE_NOT_FOUND;}
 for(unsigned k=0;k<6;k++){
  if(mode%2==0)e=enc(o,cap,p,mac[k]);else{e=dec(o,cap,p,&v);if(!e){if(v>255)return ERROR_INSTANCE_NOT_FOUND;mac[k]=(uint8_t)v;}}
  if(e)return e;
 }return NO_ERROR;
}
static error_t actual(unsigned mode,uint8_t *o,size_t cap,size_t *p,MacAddr *m){
 if(mode==0)return mibEncodeMacAddr(o,cap,p,m);
 if(mode==1)return mibDecodeMacAddr(o,cap,p,m);
 if(mode==2)return mibEncodePhysAddr(o,cap,p,m);
 return mibDecodePhysAddr(o,cap,p,m);
}
static void check(unsigned mode,unsigned pair,size_t cap,size_t start,unsigned offset,unsigned pattern){
 uint8_t a[64],want[64];for(unsigned k=0;k<64;k++)a[k]=(uint8_t)(pair*17+k*31);
 uint8_t *o=a+8,*m=a+offset;
 if(mode%2==0){m[0]=(uint8_t)(pair/256);m[1]=(uint8_t)pair;for(unsigned k=2;k<6;k++)m[k]=(uint8_t)(pair/(k+1)+k*17);}
 else {for(unsigned k=0;k<16;k++)o[k]=(uint8_t)(pair/(k+1)+k*17);o[start]=(uint8_t)(pair/256);o[start+1]=(uint8_t)pair;
  if(pattern){unsigned p=(unsigned)start;if(mode==3)o[p++]=6;for(unsigned k=0;k<6;k++){unsigned byte=(pair/(k+1)+k*17)&255;if(pattern==1)byte%=128;if(byte>=128)o[p++]=129;o[p++]=(uint8_t)(byte%128);}}
 }
 memcpy(want,a,sizeof a);size_t pos=start,wp=start;error_t expected=oracle(mode,want+8,cap,&wp,want+offset);error_t got=actual(mode,o,cap,&pos,(MacAddr *)m);count[mode]++;
 assert(got==expected && pos==wp && memcmp(a,want,sizeof a)==0);
}
int main(void){
 for(unsigned mode=0;mode<4;mode++){
  for(unsigned pair=0;pair<65536;pair++)for(size_t n=0;n<14;n++)for(size_t start=0;start<2;start++)check(mode,pair,n,start,40,0);
  for(unsigned pair=0;pair<65536;pair++)for(unsigned pattern=1;pattern<=2;pattern++)check(mode,pair,16,1,40,pattern);
  const unsigned offsets[]={8,9,10,12,16,20};
  for(unsigned pair=0;pair<256;pair++)for(unsigned offset=0;offset<6;offset++)for(size_t cap=0;cap<14;cap++)for(unsigned pattern=0;pattern<=2;pattern++)check(mode,pair*257,cap,0,offsets[offset],pattern);
 }
 MacAddr m={{0}};const size_t ro=0;
 assert(mibEncodeMacAddr(NULL,0,(size_t *)&ro,&m)==ERROR_BUFFER_OVERFLOW);count[0]++;
 assert(mibEncodePhysAddr(NULL,0,(size_t *)&ro,NULL)==ERROR_BUFFER_OVERFLOW);count[2]++;
 assert(mibDecodeMacAddr(NULL,0,(size_t *)&ro,NULL)==ERROR_INSTANCE_NOT_FOUND);count[1]++;
 assert(mibDecodePhysAddr(NULL,0,(size_t *)&ro,NULL)==ERROR_INSTANCE_NOT_FOUND);count[3]++;
 uint8_t large[]={130,0};size_t p=0;assert(mibDecodeMacAddr(large,2,&p,NULL)==ERROR_INSTANCE_NOT_FOUND && p==2);count[1]++;
 uint8_t wrong[]={5};p=0;assert(mibDecodePhysAddr(wrong,1,&p,NULL)==ERROR_INSTANCE_NOT_FOUND && p==1);count[3]++;
 // A short initialized source prefix suffices when encoding rejects that first byte.
 MacAddr partial;partial.b[0]=255;assert(mibEncodeMacAddr(NULL,1,(size_t *)&ro,&partial)==ERROR_BUFFER_OVERFLOW);count[0]++;
 for(unsigned k=0;k<4;k++)printf("mode=%u actual_calls=%lu\n",k,count[k]);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();expected=[2030594,2030594,2030593,2030594]
for k,count in enumerate(expected):assert f'mode={k} actual_calls={count}' in text
v.write_json(w/'result.json',{'actual_calls':sum(expected),'per_function':dict(zip(['mibEncodeMacAddr','mibDecodeMacAddr','mibEncodePhysAddr','mibDecodePhysAddr'],expected)),'scope':'Arithmetic oracle, full byte frames, exhaustive first two bytes and capacities, valid encodings and deliberate byte-buffer overlap, read-only empty/error cursors and unused NULL outputs. This is native evidence, not a proof of the general contracts.'})
print(text,flush=True)
