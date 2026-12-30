"""Check actual DHCP option lookup with a subtraction-bounded byte-parser oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcp__dhcp_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "dhcp/dhcp_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(DhcpMessage)==240 && sizeof(DhcpOption)==2 && sizeof(size_t)==8 && DHCP_OPT_PAD==0 && DHCP_OPT_END==255,"Reviewed DHCP layout");
static void *oracle(uint8_t *p,size_t n,uint8_t selector){
 size_t cursor=0;
 while(cursor<n){unsigned code=p[cursor];if(code==255)return NULL;if(code==0){cursor++;continue;}if(n-cursor<2)return NULL;unsigned count=p[cursor+1];if(count>n-cursor-2)return NULL;if(code==selector)return p+cursor;cursor+=(size_t)count+2;}
 return NULL;
}
static void check(uint8_t *storage,size_t offset,size_t n,uint8_t selector){
 uint8_t saved[800];memcpy(saved,storage,800);void *expected=oracle(storage+offset+240,n,selector);assert(dhcpGetOption((DhcpMessage *)(storage+offset),240+n,selector)==expected);assert(memcmp(storage,saved,800)==0);
}
int main(void){
 unsigned long calls=0;uint8_t storage[800];
 for(unsigned code=0;code<256;code++)for(unsigned selector=0;selector<256;selector++)for(unsigned mode=0;mode<4;mode++)for(unsigned ci=0;ci<8;ci++){
  size_t offsets[]={0,1,7},lengths[]={0,1,2,3,4,8,16,32};uint8_t counts[]={0,1,2,255};size_t offset=offsets[code%3];uint8_t *p=storage+offset+240;memset(storage,(code+selector)%256,sizeof storage);p[0]=(uint8_t)code;p[1]=counts[mode];p[2]=0;p[3]=3;p[4]=0;p[5]=255;check(storage,offset,lengths[ci],(uint8_t)selector);calls++;
 }
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned alignment=0;alignment<3;alignment++)for(unsigned choice=0;choice<4;choice++)for(unsigned si=0;si<3;si++){
  size_t offsets[]={0,1,7};size_t offset=offsets[alignment];uint8_t *p=storage+offset+240;unsigned first=seed%256,second=seed/256;size_t lengths[]={2,first+2,first+4,first+second+4};uint8_t selectors[]={3,4,5};
  memset(storage,(seed+17)%256,sizeof storage);p[0]=3;p[1]=(uint8_t)first;p[first+2]=4;p[first+3]=(uint8_t)second;check(storage,offset,lengths[choice],selectors[si]);calls++;
 }
 for(unsigned n=0;n<=240;n++){assert(dhcpGetOption(NULL,n,0)==NULL);calls++;assert(dhcpGetOption((DhcpMessage *)(storage+800),n,255)==NULL);calls++;}
 static const uint8_t readonly[244]={[240]=3,[241]=0,[242]=255};assert(dhcpGetOption((const DhcpMessage *)readonly,244,3)==(const void *)(readonly+240));calls++;assert(dhcpGetOption((const DhcpMessage *)readonly,244,255)==NULL);calls++;
 uint8_t unwrittenHeader[244];unwrittenHeader[240]=0;unwrittenHeader[241]=4;unwrittenHeader[242]=0;unwrittenHeader[243]=255;assert(dhcpGetOption((DhcpMessage *)unwrittenHeader,244,4)==(void *)(unwrittenHeader+241));calls++;
 assert(calls==4456933UL);printf("actual_calls=%lu; subtraction-bounded first-match oracle, full code/selector and length-octet pairs, byte frames, no-access and read-only input passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':4456933,'scope':'Actual dhcpGetOption body; subtraction-bounded byte-parser first-match oracle. All code/selector pairs over four first-length patterns and eight extents (2097152 calls), all length-octet pairs over four extents/three offsets/three selectors (2359296), all 241 short/header-only lengths with NULL and one-past arguments (482), actual read-only input (2) and unwritten fixed header (1). Complete 800-byte input frames in patterned cases. ASan/UBSan.'});print((out/'run.log').read_text())
