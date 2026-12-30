"""Original seed-wrapper argument, overlap, bounded-copy and delegation checks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/net_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NET_RAND_SEED_SIZE==16 && sizeof(Eui64)==8,"Reviewed sixteen-byte destination and identifier extent");
static NetContext context,expected;static NetInterface iface,old_iface;static uint8_t external[32],old_external[32];
static const uint8_t readonly_seed[16]={0,255,1,254,2,253,3,252,4,251,5,250,6,249,7,248};
static unsigned long success,invalid,overlaps,reference_helpers,wraps;
static void check(unsigned pattern,unsigned mode,size_t length){
 memset(&context,(pattern+mode)&255,sizeof context);memset(&iface,(pattern+9)&255,sizeof iface);
 const int32_t running[]={0,1,-1,INT32_MIN,INT32_MAX};context.running=running[mode];context.interfaces=&iface;context.randState.counter=mode==2?UINT16_MAX:(uint16_t)(pattern*257U+mode);
 for(unsigned j=0;j<8;j++)iface.eui64.b[j]=(uint8_t)(pattern+17*j);
 for(unsigned j=0;j<32;j++)external[j]=(uint8_t)(pattern+31*j);
 memcpy(&expected,&context,sizeof context);memcpy(&old_iface,&iface,sizeof iface);memcpy(old_external,external,sizeof external);
 const uint8_t *seed=external,*reference=external;
 if(mode>=1 && mode<=3){
  size_t offset=offsetof(NetContext,randSeed)+(mode==2?1:0)-(mode==3?1:0);
  seed=(const uint8_t *)&context+offset;reference=(const uint8_t *)&expected+offset;overlaps++;
 }else if(mode==4)seed=reference=readonly_seed;
 size_t j=0;for(unsigned i=0;i<16;i++){expected.randSeed[i]=reference[j];j++;if(j>=length)j=0;}
 uint16_t old_counter=expected.randState.counter;netInitRand(&expected);reference_helpers++;
 error_t result=netSeedRand(&context,seed,length);success++;wraps+=old_counter==UINT16_MAX;
 assert(result==NO_ERROR);assert(context.randState.counter==(uint16_t)(old_counter+1U));
 assert(!memcmp(&context,&expected,sizeof context));assert(!memcmp(&iface,&old_iface,sizeof iface));assert(!memcmp(external,old_external,sizeof external));
}
int main(void){
 for(unsigned p=0;p<256;p++)for(unsigned mode=0;mode<5;mode++){
  for(size_t length=1;length<=17;length++)check(p,mode,length);
  check(p,mode,SIZE_MAX);
 }
 for(size_t i=0;i<65536;i++){
  size_t length=i*(SIZE_MAX/UINT16_MAX);
  assert(netSeedRand(NULL,external+32,length)==ERROR_INVALID_PARAMETER);invalid++;assert(!memcmp(&context,&expected,sizeof context));
  assert(netSeedRand(&context+1,NULL,length)==ERROR_INVALID_PARAMETER);invalid++;assert(!memcmp(&context,&expected,sizeof context));
  assert(netSeedRand(&context,external+32,0)==ERROR_INVALID_PARAMETER);invalid++;assert(!memcmp(&context,&expected,sizeof context));
 }
 static const NetContext readonly_context={0};
 assert(netSeedRand((NetContext *)&readonly_context,NULL,SIZE_MAX)==ERROR_INVALID_PARAMETER);invalid++;
 assert(netSeedRand((NetContext *)&readonly_context,readonly_seed,0)==ERROR_INVALID_PARAMETER);invalid++;
 printf("success=%lu; invalid=%lu; overlaps=%lu; reference_helpers=%lu; wraps=%lu; original bodies, bounded sequential copy, aliases, fullwidth lengths, readonly/onepast inactive arguments and full frames passed\n",success,invalid,overlaps,reference_helpers,wraps);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c','core/net_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(success|invalid|overlaps|reference_helpers|wraps)=(\d+);',text)};assert len(counts)==5;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
