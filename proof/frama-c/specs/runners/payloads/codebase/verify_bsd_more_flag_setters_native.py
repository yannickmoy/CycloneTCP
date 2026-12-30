"""ASan/UBSan checks of actual flag setters, errno and no-RTOS lock bodies."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-more-flag-setters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(IPV6_SUPPORT==ENABLED && TCP_SUPPORT==ENABLED && sizeof(uint_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 NetContext *contexts=malloc(2*sizeof(NetContext)),*wantedContexts=malloc(2*sizeof(NetContext));assert(contexts && wantedContexts);
 socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};int_t inputs[]={INT_MIN,-1,0,1,INT_MAX};
 for(uint32_t seed=0;seed<4096;seed++){
  memset(contexts,seed&255,2*sizeof(NetContext));memcpy(wantedContexts,contexts,2*sizeof(NetContext));uint32_t flags[]={seed,(seed<<16)|seed,UINT32_MAX-seed};
  for(unsigned flag=0;flag<3;flag++)for(unsigned input=0;input<5;input++)for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   memset(sockets,seed&255,sizeof sockets);CONTEXT_SETUPsockets[slot].options=flags[flag];memcpy(expected,sockets,sizeof sockets);
   int_t values[3]={INT_MIN,12345,INT_MAX},wanted[3];values[slot]=inputs[input];memcpy(wanted,values,sizeof values);
   int_t status=sizes[len]<4?SOCKET_ERROR:SOCKET_SUCCESS;
   if(status==SOCKET_SUCCESS){
    unsigned bit=(flags[flag]/MASK)%2;
    if(values[slot]!=0 && bit==0)expected[slot].options=flags[flag]+MASK;
    else if(values[slot]==0 && bit!=0)expected[slot].options=flags[flag]-MASK;
   }else expected[slot].errnoCode=EFAULT;
   assert(FN(&sockets[slot],&values[slot],sizes[len])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);
  }
  assert(memcmp(contexts,wantedContexts,2*sizeof(NetContext))==0);
 }
 free(contexts);free(wantedContexts);
 NetContext *context=malloc(sizeof(NetContext));assert(context);Socket fresh;const int_t value=-1;
 MINIMAL_CONTEXT_SETUPfresh.options=0;
 assert(FN(&fresh,&value,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && fresh.options==0);calls++;
 assert(FN(&fresh,&value,INT_MAX)==SOCKET_SUCCESS);assert(fresh.options==MASK && fresh.errnoCode==EFAULT);calls++;free(context);
 assert(calls==1290242UL);return calls;
}
'''.replace('FN',t['fn']).replace('MASK',t['mask']).replace('MINIMAL_CONTEXT_SETUP','fresh.netContext=context;' if t['uses_locks'] else '').replace('CONTEXT_SETUP','sockets[slot].netContext=&contexts[(seed+slot)&1];' if t['uses_locks'] else '')
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+f'assert(calls=={len(items)*1290242}UL);'+r'printf("actual_calls=%lu; actual setters, errno, lock/mutex bodies; signed values/lengths and complete frames passed\n",calls);}'+'\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-more-flag-setters-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==len(items)*1290242
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':1290242,'inputs_unchanged':True,'scope':'Original setters and core/bsd_socket_misc.c, core/net.c, Common/os_port_none.c helpers; ASan/UBSan.4096 seeds in three uint32 flag partitions, five signed values including zero/INT_MIN/INT_MAX, three object/input positions, seven signed lengths including INT_MIN/INT_MAX, all256 object patterns, two valid NetContexts, complete Socket/input frames per call, NetContext frames per seed group, two minimal initialization calls with const input. Arithmetic bit reference. Finite tests, not exhaustive flags/input cross product.'});print(text)
