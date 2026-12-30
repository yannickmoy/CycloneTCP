"""ASan/UBSan controls for actual broadcast/MSS setters and helpers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-scalar-helper-setters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#ifdef NDEBUG
#error Controls require active assertions
#endif
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
_Static_assert(sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0 && sizeof(size_t)==8 && TCP_MIN_MSS==64 && TCP_MAX_MSS==1430,"Reviewed widths and bounds");
static uint32_t broadcast(uint32_t old,int value){unsigned set=(old/SOCKET_OPTION_BROADCAST)%2;return value ? old+(set?0:SOCKET_OPTION_BROADCAST) : old-(set?SOCKET_OPTION_BROADCAST:0);}
static uint16_t maxseg(int value){if(value<0)return TCP_MAX_MSS;int64_t n=value;if(n<TCP_MIN_MSS)n=TCP_MIN_MSS;if(n>TCP_MAX_MSS)n=TCP_MAX_MSS;return n;}
'''
for t in items:
 flag=t['kind']=='flag'
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 NetContext *contexts=malloc(2*sizeof(NetContext)),*wantedContexts=malloc(2*sizeof(NetContext));assert(contexts && wantedContexts);
 socklen_t lengths[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(unsigned seed=0;seed<4096;seed++){
  INPUTS
  memset(contexts,seed&255,2*sizeof(NetContext));memcpy(wantedContexts,contexts,2*sizeof(NetContext));
  LOOPS for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   memset(sockets,seed&255,sizeof sockets);sockets[slot].netContext=&contexts[(seed+slot)&1];OLD_FIELD memcpy(expected,sockets,sizeof sockets);
   int_t values[3]={INT_MIN,12345,INT_MAX},wanted[3];values[slot]=inputs[input];memcpy(wanted,values,sizeof values);
   int_t status=lengths[len]<4?SOCKET_ERROR:SOCKET_SUCCESS;
   if(status==SOCKET_SUCCESS)expected[slot].FIELD=REFERENCE;else expected[slot].errnoCode=EFAULT;
   assert(FN(&sockets[slot],&values[slot],lengths[len])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);
  }
  assert(memcmp(contexts,wantedContexts,2*sizeof(NetContext))==0);
 }
 free(contexts);free(wantedContexts);
 NetContext *context=malloc(sizeof(NetContext));assert(context);Socket fresh;fresh.netContext=context;INIT
 const int_t value=-1;
 assert(FN(&fresh,&value,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT);calls++;
 assert(FN(&fresh,&value,INT_MAX)==SOCKET_SUCCESS);assert(fresh.FIELD==EXPECTED && fresh.errnoCode==EFAULT);calls++;free(context);
 assert(calls==COUNT);return calls;
}
'''.replace('FN',t['fn']).replace('INPUTS','int_t inputs[]={INT_MIN,-1,0,1,INT_MAX};uint32_t flags[]={seed,(seed<<16)|seed,UINT32_MAX-seed};' if flag else 'int_t inputs[]={(int_t)seed,-1-(int_t)seed,INT_MAX-(int_t)seed,INT_MIN+(int_t)seed};').replace('LOOPS','for(unsigned f=0;f<3;f++)for(unsigned input=0;input<5;input++)' if flag else 'for(unsigned input=0;input<4;input++)').replace('OLD_FIELD','sockets[slot].options=flags[f];' if flag else '').replace('FIELD',t['field']).replace('REFERENCE','broadcast(sockets[slot].options,values[slot])' if flag else 'maxseg(values[slot])').replace('INIT','fresh.options=0;' if flag else '').replace('EXPECTED','SOCKET_OPTION_BROADCAST' if flag else 'TCP_MAX_MSS').replace('COUNT','1290242UL' if flag else '344066UL')
s+=r'''
static unsigned check_helpers(void){
 NetContext *context=malloc(sizeof(NetContext)),*expected=malloc(sizeof(NetContext));assert(context && expected);unsigned calls=0;
 uint32_t flags[]={0,SOCKET_OPTION_BROADCAST,UINT32_MAX-SOCKET_OPTION_BROADCAST,UINT32_MAX};int values[]={INT_MIN,-1,0,1,INT_MAX};
 for(unsigned i=0;i<4;i++)for(unsigned j=0;j<5;j++){
  memset(context,0x71,sizeof(NetContext));Socket *socket=&context->socketTable[0];socket->netContext=context;socket->options=flags[i];memcpy(expected,context,sizeof(NetContext));expected->socketTable[0].options=broadcast(flags[i],values[j]);
  assert(socketEnableBroadcast(NULL,values[j])==ERROR_INVALID_PARAMETER);calls++;
  assert(socketEnableBroadcast(socket,values[j])==NO_ERROR);calls++;assert(memcmp(context,expected,sizeof(NetContext))==0);
 }
 size_t sizes[]={0,TCP_MIN_MSS-1,TCP_MIN_MSS,TCP_MIN_MSS+1,TCP_MAX_MSS-1,TCP_MAX_MSS,TCP_MAX_MSS+1,UINT16_MAX,UINT32_MAX,SIZE_MAX};
 for(unsigned i=0;i<10;i++){
  memset(context,0x65,sizeof(NetContext));Socket *socket=&context->socketTable[0];socket->netContext=context;memcpy(expected,context,sizeof(NetContext));uint64_t reference=sizes[i];if(reference<TCP_MIN_MSS)reference=TCP_MIN_MSS;if(reference>TCP_MAX_MSS)reference=TCP_MAX_MSS;expected->socketTable[0].mss=reference;
  assert(socketSetMaxSegmentSize(NULL,sizes[i])==ERROR_INVALID_PARAMETER);calls++;
  assert(socketSetMaxSegmentSize(socket,sizes[i])==NO_ERROR);calls++;assert(memcmp(context,expected,sizeof(NetContext))==0);
 }
 free(context);free(expected);assert(calls==60);return calls;
}
int main(void){unsigned long calls=check_socketSetSoBroadcastOption()+check_socketSetTcpMaxSegOption();unsigned helpers=check_helpers();assert(calls==1634308UL);printf("actual_calls=%lu; helper_calls=%u; signed scalar inputs, complete frames and containing-context controls passed\n",calls,helpers);}
''';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-scalar-helper-setters-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','core/socket.c','core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); helper_calls=(\d+);',text);assert m and int(m[1])==1634308 and int(m[2])==60
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':{'socketSetSoBroadcastOption':1290242,'socketSetTcpMaxSegOption':344066},'actual_scalar_helper_calls':60,'inputs_unchanged':True,'scope':'Actual setters, socket helpers, errno and no-RTOS lock bodies; ASan/UBSan, active assertions. 4096 seeds; broadcast three uint32 flag partitions and five signed inputs; MSS four signed partitions; three positions; seven signed lengths; all256 object patterns; two valid contexts; complete Socket/input frames per call, context frames per seed. Two minimal calls each with const negative input. Forty direct broadcast and twenty direct MSS NULL/non-NULL calls with Socket inside its owning context, full containing-context frames. Finite tests, not exhaustive signed space.'});print(text)
