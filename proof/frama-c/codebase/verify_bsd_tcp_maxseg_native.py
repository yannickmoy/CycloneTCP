"""ASan/UBSan checks of actual TCP MAXSEG getter, errno and no-RTOS lock bodies."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(TCP_SUPPORT==ENABLED && sizeof(TcpState)==4 && (TcpState)-1>0 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed TCP enum and signed length widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
int main(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 NetContext *contexts=malloc(2*sizeof(NetContext)),*wantedContexts=malloc(2*sizeof(NetContext));assert(contexts && wantedContexts);
 socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};TcpState states[]={TCP_STATE_CLOSED,TCP_STATE_LISTEN,TCP_STATE_ESTABLISHED,(TcpState)UINT_MAX};
 for(unsigned mss=0;mss<=UINT16_MAX;mss++){
  memset(contexts,mss&255,2*sizeof(NetContext));memcpy(wantedContexts,contexts,2*sizeof(NetContext));
  for(unsigned mode=0;mode<2;mode++)for(unsigned state=0;state<4;state++)for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   unsigned smss=mode?UINT16_MAX-mss:mss;
   memset(sockets,mss&255,sizeof sockets);sockets[slot].netContext=&contexts[(mss+slot)&1];sockets[slot].mss=(uint16_t)mss;sockets[slot].smss=(uint16_t)smss;sockets[slot].state=states[state];memcpy(expected,sockets,sizeof sockets);
   int_t values[3]={INT_MIN,12345,INT_MAX},wanted[3];socklen_t lengths[3]={-7,29,INT_MAX},wantedLengths[3];lengths[slot]=sizes[len];memcpy(wanted,values,sizeof values);memcpy(wantedLengths,lengths,sizeof lengths);
   int_t status=sizes[len]<4?SOCKET_ERROR:SOCKET_SUCCESS;
   if(status==SOCKET_SUCCESS)wanted[slot]=(int_t)(state<2?mss:smss);else expected[slot].errnoCode=EFAULT;
   assert(socketGetTcpMaxSegOption(&sockets[slot],&values[slot],&lengths[slot])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);assert(memcmp(lengths,wantedLengths,sizeof lengths)==0);
  }
  assert(memcmp(contexts,wantedContexts,2*sizeof(NetContext))==0);
 }
 free(contexts);free(wantedContexts);
 NetContext *context=malloc(sizeof(NetContext));assert(context);Socket fresh;int_t value;socklen_t length=0;
 fresh.netContext=context;fresh.state=TCP_STATE_LISTEN;fresh.mss=197;fresh.smss=991;
 assert(socketGetTcpMaxSegOption(&fresh,&value,&length)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && length==0);calls++;
 length=INT_MAX;assert(socketGetTcpMaxSegOption(&fresh,&value,&length)==SOCKET_SUCCESS);assert(value==197 && length==INT_MAX && fresh.errnoCode==EFAULT);calls++;free(context);
 assert(calls==11010050UL);printf("actual_calls=%lu; actual getter, errno, lock/mutex bodies; all uint16 MSS values, state branches, signed lengths and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-tcp-maxseg-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==11010050
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':11010050,'inputs_unchanged':True,'scope':'Original getter and core/bsd_socket_misc.c, core/net.c, Common/os_port_none.c helpers; ASan/UBSan. All65536 MSS values, equal/complement SMSS values, CLOSED/LISTEN/ESTABLISHED/UINT_MAX states, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, all256 object patterns, two valid NetContexts, complete Socket/output/length frames per call, NetContext frames per MSS group, two minimal initialization calls. Finite tests, not exhaustive state/MSS/SMSS cross product.'});print(text)
