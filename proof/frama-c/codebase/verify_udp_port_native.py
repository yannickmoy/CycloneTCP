"""Exercise the actual UDP port lookup across every uint16 port and table position."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__udp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/udp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SOCKET_MAX_COUNT==16 && UDP_CALLBACK_TABLE_SIZE==20,"Reviewed capacities");
static unsigned invoked;
static void callback(NetInterface *interface,const IpPseudoHeader *pseudoHeader,
 const UdpHeader *header,const NetBuffer *buffer,size_t offset,
 const NetRxAncillary *ancillary,void *param) {
 (void)interface;(void)pseudoHeader;(void)header;(void)buffer;(void)offset;(void)ancillary;(void)param;
 invoked=1;
}
static NetContext context,snapshot;
static unsigned long calls;
static void check(uint16_t port,bool_t expected) {
 bool_t result=udpIsPortInUse(&context,port);calls++;
 assert(result==expected);assert(memcmp(&context,&snapshot,sizeof context)==0);assert(invoked==0);
}
static void setup(unsigned pattern) {
 memset(&context,pattern,sizeof context);
 for(unsigned i=0;i<SOCKET_MAX_COUNT;i++)context.socketTable[i].type=SOCKET_TYPE_STREAM;
 for(unsigned i=0;i<UDP_CALLBACK_TABLE_SIZE;i++)context.udpCallbackTable[i].callback=NULL;
}
int main(void) {
 const uint16_t boundaries[]={0,1,7,8,53,67,68,127,128,255,256,1023,32767,32768,65534,65535};
 for(unsigned p=0;p<=UINT16_MAX;p++) {
  unsigned si=p%SOCKET_MAX_COUNT,ci=p%UDP_CALLBACK_TABLE_SIZE;
  setup(p&255);memcpy(&snapshot,&context,sizeof context);check((uint16_t)p,FALSE);
  context.socketTable[si].type=SOCKET_TYPE_DGRAM;context.socketTable[si].localPort=(uint16_t)p;
  memcpy(&snapshot,&context,sizeof context);check((uint16_t)p,TRUE);check((uint16_t)(p+1),FALSE);
  context.socketTable[si].type=SOCKET_TYPE_STREAM;
  context.udpCallbackTable[ci].callback=callback;context.udpCallbackTable[ci].port=(uint16_t)p;
  memcpy(&snapshot,&context,sizeof context);check((uint16_t)p,TRUE);check((uint16_t)(p+1),FALSE);
 }
 for(unsigned k=0;k<sizeof boundaries/sizeof boundaries[0];k++)for(unsigned slot=0;slot<36;slot++) {
  uint16_t p=boundaries[k];setup(k);
  if(slot<16) {context.socketTable[slot].type=SOCKET_TYPE_DGRAM;context.socketTable[slot].localPort=p;}
  else {context.udpCallbackTable[slot-16].callback=callback;context.udpCallbackTable[slot-16].port=p;}
  memcpy(&snapshot,&context,sizeof context);check(p,TRUE);check((uint16_t)(p+1),FALSE);
 }
 /* Mixed tables, duplicate hits, and non-UDP socket representation extremes. */
 setup(0x5a);
 for(unsigned i=0;i<16;i++) {context.socketTable[i].type=SOCKET_TYPE_DGRAM;context.socketTable[i].localPort=65535;}
 for(unsigned i=0;i<20;i++) {context.udpCallbackTable[i].callback=callback;context.udpCallbackTable[i].port=65535;}
 memcpy(&snapshot,&context,sizeof context);check(65535,TRUE);check(0,FALSE);
 for(unsigned i=0;i<16;i++)context.socketTable[i].type=(SocketType)UINT32_MAX;
 for(unsigned i=0;i<20;i++)context.udpCallbackTable[i].callback=NULL;
 memcpy(&snapshot,&context,sizeof context);check(65535,FALSE);
 assert(calls==328835);printf("calls=%lu; context_bytes=%zu; exact lookup, full frame and zero callback invocations passed\n",calls,sizeof context);
}
''')
extra={pathlib.Path(__file__).resolve(),native,control,profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':328835,'all_uint16_queries':True,'every_table_position_boundary_queries':True,'complete_context_frame':True,'callbacks_invoked':0,'scope':'Every port with cyclic socket/callback hit position, misses at the next uint16 value, empty tables, 16 boundary ports at all 36 slots, duplicate hits and UINT32_MAX inactive socket type. Native initialized object patterns complement formal inactive-port-unwritten controls.'});print('328835 actual UDP port lookups passed with ASan/UBSan and complete context frames.')
