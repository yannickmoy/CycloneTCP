"""Exercise actual Ethernet CRC verification and helper with guarded read-only inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
_Static_assert(ETH_FAST_CRC_SUPPORT==DISABLED && sizeof(EthHeader)==14 && sizeof(uint_t)==4 && sizeof(size_t)==8,"Pinned bitwise branch and widths");
typedef struct {uint64_t before[2];NetInterface interface;NicDriver driver;uint8_t frame[260];uint64_t after[2];} Embedded;
static Embedded object,snapshot;static unsigned long software,hardware,shorts,readonly_calls,aliases,partial;
static uint32_t reference(const uint8_t *p,size_t n){uint64_t c=UINT64_C(0xffffffff);for(size_t i=0;i<n;i++){c^=p[i];for(unsigned j=0;j<8;j++)c=(c/2)^((c%2)?UINT64_C(0xedb88320):0);}return (uint32_t)(UINT64_C(0xffffffff)-c);}
static void check(const uint8_t *frame,size_t len,error_t expected){memcpy(&snapshot,&object,sizeof object);assert(ethCheckCrc(&object.interface,frame,len)==expected);assert(!memcmp(&object,&snapshot,sizeof object));}
static const NicDriver readonly_driver={.autoCrcVerif=1};static const NetInterface readonly_interface={.nicDriver=&readonly_driver};
int main(void){
 assert(reference((const uint8_t*)"123456789",9)==3421780262U);
 for(uint32_t s=0;s<65536;s++){
  memset(&object,s&255,sizeof object);object.interface.nicDriver=&object.driver;object.driver.autoCrcVerif=0;size_t payload=14+s%243;
  for(size_t i=0;i<payload;i++)object.frame[i]=(uint8_t)(s+i*37);object.frame[0]=s&255;object.frame[1]=s>>8;
  uint32_t crc=reference(object.frame,payload);for(unsigned j=0;j<4;j++)object.frame[payload+j]=(uint8_t)(crc>>(j*8));assert(reference(object.frame,payload+4)==0x2144DF1CU);check(object.frame,payload+4,NO_ERROR);software++;
  object.frame[s%payload]^=(uint8_t)(1U<<(s%8));assert(reference(object.frame,payload+4)!=0x2144DF1CU);check(object.frame,payload+4,ERROR_WRONG_CHECKSUM);software++;
  object.driver.autoCrcVerif=(s&1)?(bool_t)(s+1):(bool_t)(-1-(int)s);check(NULL,SIZE_MAX,NO_ERROR);hardware++;check(NULL,18,NO_ERROR);hardware++;
  assert(ethCheckCrc(NULL,NULL,s%18)==ERROR_INVALID_LENGTH);shorts++;assert(ethCheckCrc((NetInterface*)&readonly_interface,NULL,SIZE_MAX)==NO_ERROR);readonly_calls++;
  object.driver.autoCrcVerif=0;const uint8_t *shared=(const uint8_t*)&object.interface;error_t expected=reference(shared,18)==0x2144DF1CU?NO_ERROR:ERROR_WRONG_CHECKSUM;check(shared,18,expected);aliases++;
 }
 NetInterface i;NicDriver d;i.nicDriver=&d;d.autoCrcVerif=-1;assert(ethCheckCrc(&i,NULL,SIZE_MAX)==NO_ERROR);partial++;
 d.autoCrcVerif=0;uint8_t bad[18]={0};assert(ethCheckCrc(&i,bad,18)==ERROR_WRONG_CHECKSUM);partial++;
 printf("software=%lu; hardware=%lu; short=%lu; readonly=%lu; aliases=%lu; partial=%lu; actual handler and actual CRC helper, independent finite byte oracle, whole-object frames passed; oversized software requests not executed\n",software,hardware,shorts,readonly_calls,aliases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(software|hardware|short|readonly|aliases|partial)=(\d+);',s)};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[],oversized_software_requests_executed=False);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
