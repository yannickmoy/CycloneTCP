"""Check address bounds/encoding, whole frames and native overlapping context views."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv4__auto_ip_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv4/auto_ip_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NTOHL(AUTO_IP_ADDR_MIN)==0xa9fe0100U && NTOHL(AUTO_IP_ADDR_MAX)==0xa9fefeffU,"Reviewed address interval");
typedef union {NetContext net;AutoIpContext same;struct {uint8_t prefix[offsetof(NetContext,randState)];AutoIpContext context;} shifted;} Mixed;
static void assign_address(Ipv4Addr *dest,uint32_t host){uint8_t bytes[4]={(uint8_t)(host>>24),(uint8_t)(host>>16),(uint8_t)(host>>8),(uint8_t)host};memcpy(dest,bytes,4);}
static void check_address(const Ipv4Addr *addr){const uint8_t *p=(const uint8_t *)addr;assert(p[0]==169 && p[1]==254 && 1<=p[2] && p[2]<=254);}
int main(void){
 NetContext nets[3],expectedNets[3];AutoIpContext contexts[3],expectedContexts[3];unsigned long ordinary=0,alias=0,interval=0;
 for(uint32_t seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned en=0;en<6;en++){
  const uint32_t entropy[]={0,1,UINT32_MAX,0x80000000U,seed*1048577U,65023+seed};unsigned target=(slot+1)%3;
  memset(nets,(unsigned char)seed,sizeof nets);memset(contexts,(unsigned char)(255-seed),sizeof contexts);contexts[slot].netContext=&nets[target];nets[target].entropy=entropy[en];for(unsigned k=0;k<36;k++)nets[target].randState.s[k]=(uint8_t)(seed+37*k);
  memcpy(expectedNets,nets,sizeof nets);memcpy(expectedContexts,contexts,sizeof contexts);uint32_t value=netGenerateRand(&expectedNets[target]);assign_address(&expectedContexts[slot].linkLocalAddr,0xa9fe0100U+value%65024U);
  autoIpGenerateAddr(&contexts[slot]);ordinary++;check_address(&contexts[slot].linkLocalAddr);assert(memcmp(nets,expectedNets,sizeof nets)==0);assert(memcmp(contexts,expectedContexts,sizeof contexts)==0);
 }
 for(uint32_t seed=0;seed<256;seed++)for(unsigned mode=0;mode<2;mode++)for(unsigned en=0;en<6;en++){
  Mixed mixed,expected;memset(&mixed,(unsigned char)seed,sizeof mixed);const uint32_t entropy[]={0,1,UINT32_MAX,0x80000000U,seed*1048577U,65023+seed};mixed.net.entropy=entropy[en];AutoIpContext *ctx=mode?&mixed.shifted.context:&mixed.same;ctx->netContext=&mixed.net;memcpy(&expected,&mixed,sizeof mixed);
  uint32_t value=netGenerateRand(&expected.net);AutoIpContext *expect=mode?&expected.shifted.context:&expected.same;assign_address(&expect->linkLocalAddr,0xa9fe0100U+value%65024U);
  autoIpGenerateAddr(ctx);alias++;check_address(&ctx->linkLocalAddr);assert(memcmp(&mixed,&expected,sizeof mixed)==0);
 }
 for(uint32_t n=0;n<65024;n++){
  NetContext net;AutoIpContext ctx;memset(net.randState.s,0,36);net.entropy=n;ctx.netContext=&net;autoIpGenerateAddr(&ctx);interval++;Ipv4Addr expected;assign_address(&expected,0xa9fe0100U+n);assert(ctx.linkLocalAddr==expected);check_address(&ctx.linkLocalAddr);
 }
 assert(ordinary==4608 && alias==3072 && interval==65024);printf("ordinary=%lu; overlapping=%lu; interval=%lu; actual_calls=%lu; encoding, inclusive range and complete frames passed\n",ordinary,alias,interval,ordinary+alias+interval);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_misc.c','../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'ordinary=(\d+); overlapping=(\d+); interval=(\d+); actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[4]),'ordinary':int(m[1]),'native_overlap_controls':int(m[2]),'interval_controls':int(m[3]),'scope':'Actual generator reference with independent numeric modulo and byte serialization, all256 old patterns, six entropy partitions, three slots; native union overlap views including generator state over the context pointer; every65024 interval value from a source-linked zero-state control. Native alias experiments do not establish formal union-model correctness.'});print(text)
