"""Check actual random-data bodies with output aliases, zero lengths and full memory frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__net.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/net.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(((NetContext*)0)->randState.s)==36,"Reviewed context fields");
static void check_frame(const NetContext *old,const NetContext *cur,size_t which,size_t off,size_t length,int alias){
 const unsigned char *a=(const unsigned char *)old,*z=(const unsigned char *)cur;
 size_t state=which*sizeof(NetContext)+(offsetof(NetContext,randState)+offsetof(NetRandState,s));
 for(size_t k=0;k<3*sizeof(NetContext);k++){
  int changed=length && k>=state && k<state+36;
  if(alias && length && k>=which*sizeof(NetContext)+off && k<which*sizeof(NetContext)+off+length)changed=1;
  if(!changed)assert(a[k]==z[k]);
 }
}
int main(void){
 NetContext contexts[3],reference[3],before[3];uint8_t output[66],other[66];unsigned long helper=0,wrapper=0;
 const bool_t running[]={INT_MIN,-1,0,1,INT_MAX};
 for(uint32_t seed=0;seed<256;seed++)for(unsigned flag=0;flag<5;flag++)for(unsigned slot=0;slot<3;slot++){
  const size_t lengths[]={0,1,2,7,8,15,16,31,32,63,64}; for(unsigned li=0;li<sizeof lengths/sizeof lengths[0];li++){ size_t length=lengths[li];
   memset(contexts,(unsigned char)seed,sizeof contexts);contexts[slot].running=running[flag];contexts[slot].entropy=(seed&1)?UINT32_MAX-seed:seed*1048577U;
   for(unsigned k=0;k<36;k++)contexts[slot].randState.s[k]=(uint8_t)(seed+37*k);
   memcpy(reference,contexts,sizeof contexts);memcpy(before,contexts,sizeof contexts);memset(output,0x55,sizeof output);memset(other,0xaa,sizeof other);
   netGenerateRandData(&reference[slot],other+1,length);helper++;netGetRandData(&contexts[slot],output+1,length);wrapper++;
   assert(memcmp(contexts,reference,sizeof contexts)==0);assert(memcmp(output+1,other+1,length)==0);check_frame(before,contexts,slot,0,length,0);
   assert(output[0]==0x55 && other[0]==0xaa);for(size_t k=length+1;k<66;k++)assert(output[k]==0x55 && other[k]==0xaa);
  }
  const size_t origins[]={(offsetof(NetContext,randState)+offsetof(NetRandState,s)),offsetof(NetContext,entropy),offsetof(NetContext,running),0};
  const size_t extents[]={36,sizeof contexts[0].entropy,sizeof contexts[0].running,sizeof(NetContext)};
  for(unsigned region=0;region<4;region++)for(unsigned edge=0;edge<3;edge++){
   if(region==3 && edge==0 && !(flag==0 && (seed==0 || seed==127 || seed==255)))continue; size_t offset=origins[region]+(edge==1?extents[region]-1:0);size_t length=edge==2?0:(edge==1?1:extents[region]);
   memset(contexts,(unsigned char)seed,sizeof contexts);contexts[slot].running=running[flag];contexts[slot].entropy=(seed&1)?UINT32_MAX-seed:seed;
   memcpy(reference,contexts,sizeof contexts);memcpy(before,contexts,sizeof contexts);
   netGenerateRandData(&reference[slot],(uint8_t *)&reference[slot]+offset,length);helper++;
   netGetRandData(&contexts[slot],(uint8_t *)&contexts[slot]+offset,length);wrapper++;
   assert(memcmp(contexts,reference,sizeof contexts)==0);check_frame(before,contexts,slot,offset,length,1);
  }
 }
 netGenerateRandData(NULL,NULL,0);helper++;
 NetContext minimal;netGenerateRandData(&minimal,NULL,0);helper++;minimal.running=INT_MIN;netGetRandData(&minimal,NULL,0);wrapper++;
 printf("helper_calls=%lu; wrapper_calls=%lu; actual_calls=%lu; aliases, zero lengths, output and complete frames passed\n",helper,wrapper,helper+wrapper);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'helper_calls=(\d+); wrapper_calls=(\d+); actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[3]),'per_function':{'netGenerateRandData':int(m[1]),'netGetRandData':int(m[2])},'scope':'All256 byte seeds, five signed running flags, three context slots, eleven disjoint boundary lengths0,1,2,7,8,15,16,31,32,63,64, state/entropy/running aliases at full/last-byte/zero lengths; whole-context last-byte/zero across all seeds and full overwrite for seeds0,127,255 at INT_MIN running in all three slots, NULL zero-length controls. Actual helper delegation comparison; different old output patterns; complete context and output frames. ASan/UBSan.'});print(text)
