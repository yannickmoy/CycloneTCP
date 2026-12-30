"""ASan/UBSan checks of actual timeval setters and timeout/errno/lock helpers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-timeval-setters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#ifdef NDEBUG
#error Native controls require active assertions
#endif
_Static_assert(sizeof(struct timeval)==8 && sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed timeval and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 NetContext *contexts=malloc(2*sizeof(NetContext)),*wantedContexts=malloc(2*sizeof(NetContext));assert(contexts && wantedContexts);
 socklen_t lengths[]={INT_MIN,-1,0,7,8,9,INT_MAX};int32_t microseconds[]={0,1,999,1000,999999,1000000,-1,INT_MIN,INT_MAX};
 for(unsigned seed=0;seed<4096;seed++){
  int32_t seconds[]={(int32_t)seed,-1-(int32_t)seed,INT_MAX-(int32_t)seed,INT_MIN+(int32_t)seed,INT_MAX/1000-(int32_t)seed,INT_MAX/1000+(int32_t)seed};
  memset(contexts,seed&255,2*sizeof(NetContext));memcpy(wantedContexts,contexts,2*sizeof(NetContext));
  for(unsigned sec=0;sec<6;sec++)for(unsigned usec=0;usec<9;usec++)for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   memset(sockets,seed&255,sizeof sockets);sockets[slot].netContext=&contexts[(seed+slot)&1];memcpy(expected,sockets,sizeof sockets);
   struct timeval values[3]={{-1,31},{0,0},{INT_MAX,INT_MAX}},wanted[3];values[slot].tv_sec=seconds[sec];values[slot].tv_usec=microseconds[usec];memcpy(wanted,values,sizeof values);
   int_t status=SOCKET_SUCCESS;int64_t milliseconds=(int64_t)seconds[sec]*1000+(int64_t)microseconds[usec]/1000;
   if(lengths[len]<8){status=SOCKET_ERROR;expected[slot].errnoCode=EFAULT;}
   else if(seconds[sec]<0 || microseconds[usec]<0 || microseconds[usec]>=1000000 || milliseconds>INT32_MAX){status=SOCKET_ERROR;expected[slot].errnoCode=EINVAL;}
   else expected[slot].timeout=(seconds[sec]==0 && microseconds[usec]==0)?UINT32_MAX:(uint32_t)milliseconds;
   assert(FN(&sockets[slot],&values[slot],lengths[len])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);
  }
  assert(memcmp(contexts,wantedContexts,2*sizeof(NetContext))==0);
 }
 free(contexts);free(wantedContexts);
 NetContext *context=malloc(sizeof(NetContext));assert(context);Socket fresh;fresh.netContext=context;
 const struct timeval zero={0,0},invalid={-1,0},submillisecond={0,1},upper={2147483,647000},overshoot={2147483,648000};
 assert(FN(&fresh,&zero,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT);calls++;
 assert(FN(&fresh,&invalid,8)==SOCKET_ERROR);assert(fresh.errnoCode==EINVAL);calls++;
 assert(FN(&fresh,&zero,8)==SOCKET_SUCCESS);assert(fresh.timeout==UINT32_MAX && fresh.errnoCode==EINVAL);calls++;
 assert(FN(&fresh,&submillisecond,8)==SOCKET_SUCCESS);assert(fresh.timeout==0 && fresh.errnoCode==EINVAL);calls++;
 assert(FN(&fresh,&upper,INT_MAX)==SOCKET_SUCCESS);assert(fresh.timeout==INT32_MAX && fresh.errnoCode==EINVAL);calls++;
 assert(FN(&fresh,&overshoot,INT_MAX)==SOCKET_ERROR);assert(fresh.timeout==INT32_MAX && fresh.errnoCode==EINVAL);calls++;free(context);
 assert(calls==4644870UL);return calls;
}
'''.replace('FN',t['fn'])
s+=r'''
static unsigned check_timeout_helper(void){
 NetContext *context=malloc(sizeof(NetContext)),*expectedContext=malloc(sizeof(NetContext));assert(context && expectedContext);memset(context,0x71,sizeof(NetContext));memcpy(expectedContext,context,sizeof(NetContext));
 uint32_t values[]={0,1,999,1000,INT32_MAX,UINT32_MAX};unsigned calls=0;
 for(unsigned i=0;i<6;i++){
  Socket socket,expected;memset(&socket,0x65,sizeof socket);socket.netContext=context;memcpy(&expected,&socket,sizeof socket);expected.timeout=values[i];
  assert(socketSetTimeout(NULL,values[i])==ERROR_INVALID_PARAMETER);calls++;
  assert(socketSetTimeout(&socket,values[i])==NO_ERROR);calls++;
  assert(memcmp(&socket,&expected,sizeof socket)==0);assert(memcmp(context,expectedContext,sizeof(NetContext))==0);
 }
 free(context);free(expectedContext);assert(calls==12);return calls;
}
'''
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+f'assert(calls=={len(items)*4644870}UL);'+r'unsigned helper_calls=check_timeout_helper();printf("actual_calls=%lu; helper_calls=%u; actual timeval/timeout/errno/lock bodies, interval boundaries and complete frames passed\n",calls,helper_calls);}'+'\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-timeval-setters-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','core/socket.c','core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); helper_calls=(\d+);',text);assert m and int(m[1])==len(items)*4644870 and int(m[2])==12
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':4644870,'actual_timeout_helper_calls':12,'inputs_unchanged':True,'scope':'Original timeval setters and core/socket.c socketSetTimeout, core/bsd_socket_misc.c, core/net.c, Common/os_port_none.c; ASan/UBSan with assertions enabled.4096 seeds in six signed-second partitions including bounds; nine microsecond cases; three positions; seven signed lengths; all256 object patterns; two valid NetContexts; complete Socket/input frames per call, NetContext frames per seed group. Six minimally initialized/boundary controls per function include zero sentinel, nonzero submillisecond truncation, INT32_MAX milliseconds and first overflow. Twelve direct NULL/non-NULL timeout-helper controls over six uint32 values. Finite tests, not exhaustive timeval space.'});print(text)
