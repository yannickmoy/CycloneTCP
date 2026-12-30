"""Exercise actual NAT expiry and clock bodies against a uint64 wraparound oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(uint_t)==4 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed uint32 identity clock and scalar layout");
static uint64_t timeout(Ipv4Protocol protocol) {
 return protocol==IPV4_PROTOCOL_TCP ? NAT_TCP_SESSION_TIMEOUT : protocol==IPV4_PROTOCOL_UDP ? NAT_UDP_SESSION_TIMEOUT : NAT_ICMP_SESSION_TIMEOUT;
}
int main(void) {
 NatContext context,expected;NatSession sessions[4],want[4];unsigned long calls=0;
 unsigned counts[]={0,1,2,4};
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++) {
  uint32_t tick=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  memset(&context,seed%256,sizeof context);memset(sessions,seed%256,sizeof sessions);
  context.sessions=sessions;context.numSessions=counts[mode];
  sessions[0].protocol=IPV4_PROTOCOL_TCP;sessions[1].protocol=IPV4_PROTOCOL_UDP;sessions[2].protocol=IPV4_PROTOCOL_ICMP;sessions[3].protocol=(Ipv4Protocol)tick;
  for(unsigned j=0;j<4;j++) {
   uint64_t t=timeout(sessions[j].protocol);unsigned deltaMode=(seed+j)%4;
   uint64_t delta=deltaMode==0?t-1:deltaMode==1?t:deltaMode==2?t+1:UINT32_MAX;
   sessions[j].timestamp=(uint32_t)(((uint64_t)tick+UINT64_C(4294967296)-delta)%UINT64_C(4294967296));
  }
  memcpy(&expected,&context,sizeof context);memcpy(want,sessions,sizeof sessions);
  for(unsigned j=0;j<counts[mode];j++) {
   uint64_t elapsed=((uint64_t)tick+UINT64_C(4294967296)-sessions[j].timestamp)%UINT64_C(4294967296);
   if(sessions[j].protocol!=0 && elapsed>=timeout(sessions[j].protocol))want[j].protocol=IPV4_PROTOCOL_NONE;
  }
  systemTicks=tick;natTick(&context);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(sessions,want,sizeof sessions)==0);assert(systemTicks==tick);
 }
 systemTicks=UINT32_MAX;natTick(NULL);calls++;assert(systemTicks==UINT32_MAX);
 static const NatSession zero[4]={{0}};
 static const NatContext readonly={.sessions=(NatSession *)zero,.numSessions=4};
 natTick((NatContext *)&readonly);calls++;assert(systemTicks==UINT32_MAX);
 static const NatContext empty={.numSessions=0};natTick((NatContext *)&empty);calls++;
 memset(&context,0xA5,sizeof context);context.numSessions=0;context.sessions=NULL;memcpy(&expected,&context,sizeof context);natTick(&context);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
 context.sessions=sessions+4;memcpy(&expected,&context,sizeof context);natTick(&context);calls++;assert(memcmp(&context,&expected,sizeof context)==0);assert(systemTicks==UINT32_MAX);
 assert(calls==786437UL);printf("actual_calls=%lu; wraparound threshold oracle and complete context/session/tick frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nat-tick-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==786437;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 tick/opaque protocol partitions, counts 0,1,2,4, TCP/UDP/ICMP/opaque protocols, timeout-1/timeout/timeout+1/UINT32_MAX elapsed ages including uint32 wrap, 256 full context/table patterns, NULL and actual static const zero-protocol/empty contexts and empty NULL/one-past table pointers. Exact wide modulo expiry oracle and complete frames; ASan/UBSan. Actual no-RTOS clock, single-threaded only.'});print(text)
