"""Native port-bound, lookup, delegation and frame checks; no randomness-quality claim."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/net_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(UDP_SUPPORT==ENABLED,"UDP enabled");
static void portCallback(NetInterface *interface,const IpPseudoHeader *pseudoHeader,const UdpHeader *header,const NetBuffer *buffer,size_t offset,const NetRxAncillary *ancillary,void *param){abort();}
static NetContext context,expected;static unsigned long calls,lookups,collisions,wraps;
static uint16_t successor(uint16_t port){return port==SOCKET_EPHEMERAL_PORT_MAX?SOCKET_EPHEMERAL_PORT_MIN:port+1;}
static int occupied(const NetContext *p,uint16_t port){
 for(unsigned j=0;j<SOCKET_MAX_COUNT;j++)if(p->socketTable[j].type==SOCKET_TYPE_DGRAM && p->socketTable[j].localPort==port)return 1;
 for(unsigned j=0;j<UDP_CALLBACK_TABLE_SIZE;j++)if(p->udpCallbackTable[j].callback!=NULL && p->udpCallbackTable[j].port==port)return 1;
 return 0;
}
static void check(unsigned seed,unsigned mode){
 memset(&context,(seed+mode)&255,sizeof context);context.entropy=seed*65537U;
 for(unsigned j=0;j<36;j++)context.randState.s[j]=(uint8_t)(seed+(seed>>8)*j+j*j);
 for(unsigned j=0;j<SOCKET_MAX_COUNT;j++){context.socketTable[j].type=(seed&1)?~(seed*65537U):seed*65537U;context.socketTable[j].localPort=(uint16_t)(seed+257*j);}
 for(unsigned j=0;j<UDP_CALLBACK_TABLE_SIZE;j++){context.udpCallbackTable[j].callback=NULL;context.udpCallbackTable[j].port=(uint16_t)(seed+257*j);}
 memcpy(&expected,&context,sizeof context);
 uint16_t start=netGenerateRandRange(&expected,SOCKET_EPHEMERAL_PORT_MIN,SOCKET_EPHEMERAL_PORT_MAX),wanted=start,p=start;
 if(mode==1 || mode==2)for(unsigned j=0;j<SOCKET_MAX_COUNT;j++){
  context.socketTable[j].type=(mode==1 || j%2==0)?SOCKET_TYPE_DGRAM:SOCKET_TYPE_STREAM;context.socketTable[j].localPort=p;p=successor(p);
 }
 if(mode==2 || mode==3){
  p=successor(start);
  for(unsigned j=0;j<UDP_CALLBACK_TABLE_SIZE;j++){context.udpCallbackTable[j].callback=portCallback;context.udpCallbackTable[j].port=p;p=successor(p);}
  if(mode==3){for(unsigned j=0;j<SOCKET_MAX_COUNT;j++)context.socketTable[j].type=SOCKET_TYPE_UNUSED;context.udpCallbackTable[0].port=start;}
 }
 memcpy(expected.socketTable,context.socketTable,sizeof context.socketTable);
 memcpy(expected.udpCallbackTable,context.udpCallbackTable,sizeof context.udpCallbackTable);
 unsigned attempts=0;
 while(occupied(&context,wanted) && attempts<SOCKET_EPHEMERAL_PORT_MAX-SOCKET_EPHEMERAL_PORT_MIN+1){collisions++;if(wanted==SOCKET_EPHEMERAL_PORT_MAX)wraps++;wanted=successor(wanted);attempts++;}
 for(unsigned j=0;j<SOCKET_MAX_COUNT;j++){uint16_t q=context.socketTable[j].localPort;assert((udpIsPortInUse(&context,q)!=0)==occupied(&context,q));lookups++;}
 for(unsigned j=0;j<UDP_CALLBACK_TABLE_SIZE;j++){uint16_t q=context.udpCallbackTable[j].port;assert((udpIsPortInUse(&context,q)!=0)==occupied(&context,q));lookups++;}
 uint16_t actual=udpGetDynamicPort(&context);calls++;
 assert(actual==wanted);assert(actual>=SOCKET_EPHEMERAL_PORT_MIN && actual<=SOCKET_EPHEMERAL_PORT_MAX);assert(!occupied(&context,actual));assert(!memcmp(&context,&expected,sizeof context));
}
int main(void){
 for(unsigned seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++)check(seed,mode);
 NetContext partial;partial.entropy=UINT32_MAX;for(unsigned i=0;i<36;i++)partial.randState.s[i]=i;
 for(unsigned i=0;i<SOCKET_MAX_COUNT;i++)partial.socketTable[i].type=SOCKET_TYPE_UNUSED;
 for(unsigned i=0;i<UDP_CALLBACK_TABLE_SIZE;i++)partial.udpCallbackTable[i].callback=NULL;
 uint16_t result=udpGetDynamicPort(&partial);calls++;assert(result>=SOCKET_EPHEMERAL_PORT_MIN && result<=SOCKET_EPHEMERAL_PORT_MAX);
 for(unsigned i=0;i<SOCKET_MAX_COUNT;i++){partial.socketTable[i].type=SOCKET_TYPE_DGRAM;partial.socketTable[i].localPort=(uint16_t)(SOCKET_EPHEMERAL_PORT_MIN+i);}
 result=udpGetDynamicPort(&partial);calls++;assert(result>=SOCKET_EPHEMERAL_PORT_MIN && result<=SOCKET_EPHEMERAL_PORT_MAX);assert(!occupied(&partial,result));
 assert(collisions>0 && wraps>0);
 printf("calls=%lu; lookups=%lu; collisions=%lu; wraps=%lu; original bodies, bounds, exact scan/delegation and full context frames passed\n",calls,lookups,collisions,wraps);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/udp.c','core/net_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(calls|lookups|collisions|wraps)=(\d+);',text)};assert len(counts)==4;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
