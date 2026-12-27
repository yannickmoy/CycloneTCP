"""Exercise actual paired IPv4 error counters, including union-backed shared counters."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'ipv4__ipv4_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv4/ipv4_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_STATS_SUPPORT==ENABLED && sizeof(error_t)==4,"Enabled statistics and 32-bit errors");
typedef struct { uint64_t before[2];NetInterface interface;uint64_t after[2]; } Embedded;
typedef union {struct { unsigned char pad[offsetof(NetContext,ipv4SystemStats)];NetInterface interface; } local;struct { unsigned char pad[offsetof(NetInterface,ipv4IfStats)];NetContext context; } system; } Alias;
#define ASSERT_ALIAS(field) _Static_assert(offsetof(Alias,local.interface.ipv4IfStats.field)==offsetof(Alias,system.context.ipv4SystemStats.field),"Shared counter layout")
ASSERT_ALIAS(inHdrErrors);ASSERT_ALIAS(inAddrErrors);ASSERT_ALIAS(inUnknownProtos);ASSERT_ALIAS(inTruncatedPkts);
static Embedded object,expected;static NetContext context,context_expected;static Alias alias,alias_expected;static unsigned long regular,accepted,ignored,nulls,readonly_calls,aliases,partial;
static unsigned classify(error_t error){
 if(error==ERROR_INVALID_HEADER)return 1;if(error==ERROR_INVALID_ADDRESS)return 2;if(error==ERROR_PROTOCOL_UNREACHABLE)return 3;if(error==ERROR_INVALID_LENGTH)return 4;return 0;
}
static uint32_t *local_counter(NetInterface *p,unsigned kind){if(kind==1)return &p->ipv4IfStats.inHdrErrors;if(kind==2)return &p->ipv4IfStats.inAddrErrors;if(kind==3)return &p->ipv4IfStats.inUnknownProtos;return &p->ipv4IfStats.inTruncatedPkts;}
static uint32_t *system_counter(NetContext *p,unsigned kind){if(kind==1)return &p->ipv4SystemStats.inHdrErrors;if(kind==2)return &p->ipv4SystemStats.inAddrErrors;if(kind==3)return &p->ipv4SystemStats.inUnknownProtos;return &p->ipv4SystemStats.inTruncatedPkts;}
static uint32_t inc(uint32_t x){return x==UINT32_MAX?0:x+1;}
static void check(error_t error,uint32_t value,unsigned pattern){
 memset(&object,pattern&255,sizeof object);memset(&context,(pattern>>8)&255,sizeof context);object.interface.netContext=&context;unsigned kind=classify(error);
 if(kind){*local_counter(&object.interface,kind)=value;*system_counter(&context,kind)=UINT32_MAX-value;}
 memcpy(&expected,&object,sizeof object);memcpy(&context_expected,&context,sizeof context);
 if(kind){uint32_t *a=local_counter(&expected.interface,kind),*b=system_counter(&context_expected,kind);*a=inc(*a);*b=inc(*b);accepted++;}else ignored++;
 ipv4UpdateErrorStats(&object.interface,error);assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(&context,&context_expected,sizeof context));regular++;
}
static const NetInterface readonly_interface={0};
int main(void){
 const error_t recognized[]={ERROR_INVALID_HEADER,ERROR_INVALID_ADDRESS,ERROR_PROTOCOL_UNREACHABLE,ERROR_INVALID_LENGTH};
 for(uint32_t sample=0;sample<65536;sample++){
  uint32_t pattern=(sample<<16)|sample;
  for(unsigned k=0;k<4;k++){
   check(recognized[k],pattern,sample+k);
   memset(&alias,sample&255,sizeof alias);alias.local.interface.netContext=&alias.system.context;*local_counter(&alias.local.interface,k+1)=UINT32_MAX-sample;memcpy(&alias_expected,&alias,sizeof alias);uint32_t *want=local_counter(&alias_expected.local.interface,k+1);*want=inc(inc(*want));ipv4UpdateErrorStats(&alias.local.interface,recognized[k]);assert(!memcmp(&alias,&alias_expected,sizeof alias));aliases++;
  }
  error_t other=(error_t)pattern;check(other,pattern,sample);check(-1,pattern,sample);check(0,pattern,sample);
  if(!classify(other)){ipv4UpdateErrorStats(NULL,other);nulls++;ipv4UpdateErrorStats((NetInterface*)&readonly_interface,other);assert(readonly_interface.netContext==NULL);readonly_calls++;}
 }
 for(unsigned k=0;k<4;k++){NetInterface local;NetContext system;local.netContext=&system;*local_counter(&local,k+1)=UINT32_MAX;*system_counter(&system,k+1)=UINT32_MAX;ipv4UpdateErrorStats(&local,recognized[k]);assert(*local_counter(&local,k+1)==0 && *system_counter(&system,k+1)==0);partial++;}
 printf("regular=%lu; accepted=%lu; ignored=%lu; null=%lu; readonly=%lu; aliases=%lu; partial=%lu; actual enabled body, full-width values, partial initialization, union-backed shared counters and whole-object frames passed\n",regular,accepted,ignored,nulls,readonly_calls,aliases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|accepted|ignored|null|readonly|aliases|partial)=(\d+);',s)};assert len(counts)==7 and counts['regular']==counts['accepted']+counts['ignored'];counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
