"""Exercise enabled Ethernet error counters with exact frames and uint32 wraparound."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NET_IF_STATS_SUPPORT==ENABLED && sizeof(error_t)==4,"Enabled statistics and full 32-bit error domain");
typedef struct { uint64_t before[2];NetInterface interface;uint64_t after[2]; } Embedded;
static Embedded object,expected;static unsigned long regular,discards,errors,protocols,ignored,nulls,readonly_calls,partial,wraps;
static unsigned classify(error_t error){
 if(error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER)return 1;
 if(error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM)return 2;
 if(error==ERROR_INVALID_PROTOCOL)return 3;return 0;
}
static void check(error_t error,uint32_t a,uint32_t b,uint32_t c,unsigned pattern){
 memset(&object,pattern&255,sizeof object);object.interface.ifStats.inDiscards=a;object.interface.ifStats.inErrors=b;object.interface.ifStats.inUnknownProtos=c;memcpy(&expected,&object,sizeof object);unsigned kind=classify(error);
 if(kind==1){expected.interface.ifStats.inDiscards=a==UINT32_MAX?0:a+1;discards++;wraps+=a==UINT32_MAX;}
 else if(kind==2){expected.interface.ifStats.inErrors=b==UINT32_MAX?0:b+1;errors++;wraps+=b==UINT32_MAX;}
 else if(kind==3){expected.interface.ifStats.inUnknownProtos=c==UINT32_MAX?0:c+1;protocols++;wraps+=c==UINT32_MAX;}else ignored++;
 ethUpdateErrorStats(&object.interface,error);assert(!memcmp(&object,&expected,sizeof object));regular++;
}
static const NetInterface readonly_interface={0};
int main(void){
 const error_t recognized[]={ERROR_INVALID_ADDRESS,ERROR_WRONG_IDENTIFIER,ERROR_INVALID_LENGTH,ERROR_WRONG_CHECKSUM,ERROR_INVALID_PROTOCOL};
 for(uint32_t sample=0;sample<65536;sample++){
  uint32_t pattern=(sample<<16)|sample;
  for(unsigned k=0;k<5;k++)check(recognized[k],UINT32_MAX-sample,pattern,sample,k+sample);
  error_t other=(error_t)pattern;check(other,pattern,UINT32_MAX-sample,pattern,sample);
  check(-1,pattern,pattern,pattern,sample);check(0,pattern,pattern,pattern,sample);
  if(!classify(other)){ethUpdateErrorStats(NULL,other);nulls++;ethUpdateErrorStats((NetInterface*)&readonly_interface,other);assert(readonly_interface.ifStats.inDiscards==0 && readonly_interface.ifStats.inErrors==0 && readonly_interface.ifStats.inUnknownProtos==0);readonly_calls++;}
 }
 for(unsigned k=0;k<5;k++)check(recognized[k],UINT32_MAX,UINT32_MAX,UINT32_MAX,k);
 NetInterface a;a.ifStats.inDiscards=UINT32_MAX;ethUpdateErrorStats(&a,ERROR_INVALID_ADDRESS);assert(a.ifStats.inDiscards==0);partial++;
 NetInterface b;b.ifStats.inErrors=UINT32_MAX;ethUpdateErrorStats(&b,ERROR_WRONG_CHECKSUM);assert(b.ifStats.inErrors==0);partial++;
 NetInterface c;c.ifStats.inUnknownProtos=UINT32_MAX;ethUpdateErrorStats(&c,ERROR_INVALID_PROTOCOL);assert(c.ifStats.inUnknownProtos==0);partial++;
 printf("regular=%lu; discards=%lu; errors=%lu; protocols=%lu; ignored=%lu; null=%lu; readonly=%lu; partial=%lu; wraps=%lu; actual enabled body, full-width input samples, conditional partial initialization and embedded whole-object frames passed\n",regular,discards,errors,protocols,ignored,nulls,readonly_calls,partial,wraps);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|discards|errors|protocols|ignored|null|readonly|partial|wraps)=(\d+);',s)};assert len(counts)==9 and counts['regular']==sum(counts[k] for k in ['discards','errors','protocols','ignored']);counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
