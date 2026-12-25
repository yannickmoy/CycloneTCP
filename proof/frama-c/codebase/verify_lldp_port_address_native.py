"""Check production LLDP address generation, including overlapping native views."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(LLDP_SUPPORT==ENABLED && LLDP_TX_MODE_SUPPORT==ENABLED,"Substantive TX profile");
enum {BASE=offsetof(NetInterface,macAddr)-offsetof(LldpPortEntry,macAddr)};
typedef union {NetInterface interface;struct {uint8_t pad[BASE-4];LldpPortEntry port;} lower;struct {uint8_t pad[BASE+4];LldpPortEntry port;} upper;} Mixed;
_Static_assert(offsetof(Mixed,lower.port.macAddr)+4==offsetof(Mixed,interface.macAddr),"Lower overlap offset");
_Static_assert(offsetof(Mixed,upper.port.macAddr)==offsetof(Mixed,interface.macAddr)+4,"Upper overlap offset");
static uint64_t value(const MacAddr *a){uint64_t v=0;for(unsigned i=0;i<6;i++)v=v*256+a->b[i];return v;}
static void store(MacAddr *a,uint64_t v){for(int i=5;i>=0;i--){a->b[i]=(uint8_t)v;v/=256;}}
int main(void){
 LldpPortEntry ports[3],expectedPorts[3];LldpAgentContext context,oldContext;NetInterface interface,oldInterface;unsigned long ordinary=0,overlap=0,fresh=0;
 const uint_t counts[]={0,1,2,UINT_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned index=0;index<256;index++)for(unsigned branch=0;branch<4;branch++){
  unsigned slot=(seed+index)%3;memset(ports,(unsigned char)seed,sizeof ports);memset(&context,(unsigned char)(255-seed),sizeof context);memset(&interface,(unsigned char)seed,sizeof interface);context.interface=&interface;context.numPorts=counts[branch];ports[slot].context=&context;ports[slot].portIndex=(uint8_t)index;
  for(unsigned k=0;k<6;k++)interface.macAddr.b[k]=(uint8_t)(seed+(index%3==0?0:37*k));
  memcpy(expectedPorts,ports,sizeof ports);memcpy(&oldContext,&context,sizeof context);memcpy(&oldInterface,&interface,sizeof interface);store(&expectedPorts[slot].macAddr,value(&interface.macAddr)+(branch>=2?index:0));
  lldpGeneratePortAddr(&ports[slot]);ordinary++;assert(memcmp(ports,expectedPorts,sizeof ports)==0);assert(memcmp(&context,&oldContext,sizeof context)==0);assert(memcmp(&interface,&oldInterface,sizeof interface)==0);
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned index=0;index<256;index++)for(unsigned layout=0;layout<2;layout++)for(unsigned branch=1;branch<2;branch++){
  Mixed actual,expected;memset(&actual,(unsigned char)seed,sizeof actual);memset(&context,(unsigned char)(255-seed),sizeof context);LldpPortEntry *port=layout?&actual.upper.port:&actual.lower.port;context.interface=&actual.interface;context.numPorts=branch?UINT_MAX:1;port->context=&context;port->portIndex=(uint8_t)index;
  for(unsigned k=0;k<6;k++)actual.interface.macAddr.b[k]=(uint8_t)(seed+37*k);memcpy(&expected,&actual,sizeof actual);memcpy(&oldContext,&context,sizeof context);LldpPortEntry *want=layout?&expected.upper.port:&expected.lower.port;
  if(branch){unsigned carry=index;for(int k=5;k>=0;k--){unsigned sum=(unsigned)expected.interface.macAddr.b[k]+carry;want->macAddr.b[k]=(uint8_t)sum;carry=sum/256;}}
  else{uint8_t saved[6];memcpy(saved,expected.interface.macAddr.b,6);memcpy(want->macAddr.b,saved,6);}
  lldpGeneratePortAddr(port);overlap++;assert(memcmp(&actual,&expected,sizeof actual)==0);assert(memcmp(&context,&oldContext,sizeof context)==0);
 }
 for(unsigned branch=0;branch<3;branch++){
  LldpPortEntry port;LldpAgentContext ctx;NetInterface iface;port.context=&ctx;ctx.interface=&iface;ctx.numPorts=branch;for(unsigned k=0;k<6;k++)iface.macAddr.b[k]=255;if(branch>1)port.portIndex=255;
  lldpGeneratePortAddr(&port);fresh++;assert(value(&port.macAddr)==(branch>1?254:UINT64_C(0xffffffffffff)));
 }
 assert(ordinary==262144 && overlap==131072 && fresh==3);printf("ordinary=%lu; overlap=%lu; fresh=%lu; actual_calls=%lu; arithmetic and complete frames passed\n",ordinary,overlap,fresh,ordinary+overlap+fresh);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'ordinary=(\d+); overlap=(\d+); fresh=(\d+); actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[4]),'ordinary':int(m[1]),'native_overlap_controls':int(m[2]),'fresh_controls':int(m[3]),'scope':'All256 source-pattern seeds and all256 indices; numPorts0,1,2,UINT_MAX; disjoint uint64 arithmetic oracle and whole-object frames; two aligned union overlaps in the byte-loop branch only with source/output shifted by four bytes and a byte-sum/division oracle following actual overlap reads; unwritten output/index controls. Native union controls do not establish formal model correctness.'});print(text)
