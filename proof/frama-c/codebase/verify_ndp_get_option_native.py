"""Check actual NDP option lookup against a bounded byte-parser oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv6__ndp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv6/ndp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(NdpOption)==2 && sizeof(size_t)==8 && NDP_OPT_ANY==255,"Reviewed option format and selector");
static void *oracle(uint8_t *p,size_t n,uint8_t selector){uint64_t cursor=0;for(uint64_t step=0;step<=n/8;step++){if(cursor>n || n-cursor<2)return NULL;uint64_t span=(uint64_t)p[cursor+1]*8;if(span==0 || span>n-cursor)return NULL;if(selector==255 || p[cursor]==selector)return p+cursor;cursor+=span;}assert(0);return NULL;}
int main(void){
 unsigned long calls=0;uint8_t storage[4144],saved[4144];
 for(unsigned firstType=0;firstType<256;firstType++)for(unsigned selector=0;selector<256;selector++)for(unsigned mode=0;mode<4;mode++)for(unsigned ci=0;ci<8;ci++){
  size_t offsets[]={0,1,7},lengths[]={0,1,2,7,8,16,24,64};uint8_t units[]={0,1,2,255};uint8_t *p=storage+offsets[firstType%3];memset(storage,(firstType+selector)%256,sizeof storage);p[0]=(uint8_t)firstType;p[1]=units[mode];p[8]=(uint8_t)(firstType+1);p[9]=1;p[16]=(uint8_t)firstType;p[17]=(uint8_t)(mode&1);size_t n=lengths[ci];memcpy(saved,storage,sizeof storage);
  void *expected=oracle(p,n,(uint8_t)selector);assert(ndpGetOption(p,n,(uint8_t)selector)==expected);calls++;assert(memcmp(storage,saved,sizeof storage)==0);
 }
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned alignment=0;alignment<3;alignment++)for(unsigned choice=0;choice<4;choice++)for(unsigned si=0;si<3;si++){
  size_t offsets[]={0,1,7};uint8_t *p=storage+offsets[alignment];unsigned first=seed%256,second=seed/256;size_t lengths[]={2,first*8,first*8+2,(first+second)*8+2};uint8_t selectors[]={1,254,255};size_t n=lengths[choice];
  memset(storage,(seed+17)%256,sizeof storage);p[0]=1;p[1]=(uint8_t)first;if(first){p[first*8]=254;p[first*8+1]=(uint8_t)second;}memcpy(saved,storage,sizeof storage);
  void *expected=oracle(p,n,selectors[si]);assert(ndpGetOption(p,n,selectors[si])==expected);calls++;assert(memcmp(storage,saved,sizeof storage)==0);
 }
 assert(ndpGetOption(NULL,0,255)==NULL);calls++;assert(ndpGetOption(NULL,1,0)==NULL);calls++;
 assert(ndpGetOption(storage+4144,0,0)==NULL);calls++;assert(ndpGetOption(storage+4144,1,255)==NULL);calls++;
 static const uint8_t readonly[8]={0,1,2,3,4,5,6,7};assert(ndpGetOption((uint8_t *)readonly,8,0)==readonly);calls++;assert(ndpGetOption((uint8_t *)readonly,8,255)==readonly);calls++;
 assert(calls==4456454UL);printf("actual_calls=%lu; bounded byte-parser first-match oracle, full type/selector and length-octet pairs, byte frames and read-only input passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':4456454,'scope':'Actual ndpGetOption body; bounded uint64 byte-parser oracle with subtraction bounds, all type/selector pairs over four first-length patterns and eight extents, all length-octet pairs over four extents/three alignments/three selectors, complete input byte frames, NULL/one-past no-access cases and read-only input.'});print((out/'run.log').read_text())
