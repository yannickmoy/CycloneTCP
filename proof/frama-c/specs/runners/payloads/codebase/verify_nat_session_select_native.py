"""Exercise actual NAT session selection against a wide wraparound/first-match oracle."""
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
int main(void) {
 NatContext context,saved;NatSession sessions[4],savedSessions[4];unsigned long calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned count=0;count<=4;count++)for(unsigned mode=0;mode<6;mode++) {
  uint32_t tick=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  memset(&context,seed%256,sizeof context);memset(sessions,seed%256,sizeof sessions);context.sessions=sessions;context.numSessions=count;
  for(unsigned j=0;j<4;j++) {
   uint32_t protocol=tick+j; sessions[j].protocol=(Ipv4Protocol)(protocol==0?1:protocol);
   if((mode>=1 && mode<=4 && j==mode-1) || (mode==5 && (j==0 || j==2)))sessions[j].protocol=IPV4_PROTOCOL_NONE;
   uint32_t stamp=(seed%4==0)?tick:(seed%4==1)?tick-j:(seed%4==2)?UINT32_MAX-j:(tick^(UINT32_C(0x9E3779B9)*j));sessions[j].timestamp=stamp;
  }
  memcpy(&saved,&context,sizeof context);memcpy(savedSessions,sessions,sizeof sessions);
  int wanted=-1;uint64_t best=0;
  for(unsigned j=0;j<count;j++)if(sessions[j].protocol==IPV4_PROTOCOL_NONE){wanted=(int)j;break;}
  if(wanted<0)for(unsigned j=0;j<count;j++) {
   uint64_t age=((uint64_t)tick+UINT64_C(4294967296)-sessions[j].timestamp)%UINT64_C(4294967296);
   if(wanted<0 || age>best){wanted=(int)j;best=age;}
  }
  systemTicks=tick;NatSession *actual=natCreateSession(&context);calls++;
  assert(actual==(wanted<0?NULL:&sessions[wanted]));assert(memcmp(&context,&saved,sizeof context)==0);assert(memcmp(sessions,savedSessions,sizeof sessions)==0);assert(systemTicks==tick);
 }
 for(unsigned kind=0;kind<3;kind++)for(unsigned freeIndex=0;freeIndex<4;freeIndex++) {
  memset(&context,0xA5,sizeof context);memset(sessions,0xA5,sizeof sessions);context.sessions=sessions;context.numSessions=kind==0?UINT32_MAX:kind==1?UINT32_C(0x80000000):freeIndex+1;
  for(unsigned j=0;j<=freeIndex;j++)sessions[j].protocol=j==freeIndex?IPV4_PROTOCOL_NONE:IPV4_PROTOCOL_TCP;
  memcpy(&saved,&context,sizeof context);memcpy(savedSessions,sessions,sizeof sessions);assert(natCreateSession(&context)==&sessions[freeIndex]);calls++;
  assert(memcmp(&context,&saved,sizeof context)==0);assert(memcmp(sessions,savedSessions,sizeof sessions)==0);
 }
 static const NatSession readonly[4]={{.protocol=IPV4_PROTOCOL_TCP,.timestamp=0},{.protocol=IPV4_PROTOCOL_TCP,.timestamp=1},{.protocol=IPV4_PROTOCOL_TCP,.timestamp=2},{.protocol=IPV4_PROTOCOL_TCP,.timestamp=UINT32_MAX}};
 static const NatContext readonlyContext={.sessions=(NatSession *)readonly,.numSessions=4};systemTicks=0;assert(natCreateSession((NatContext *)&readonlyContext)==&readonly[1]);calls++;
 static const NatContext empty={.numSessions=0};assert(natCreateSession((NatContext *)&empty)==NULL);calls++;
 context.numSessions=0;context.sessions=NULL;memcpy(&saved,&context,sizeof context);assert(natCreateSession(&context)==NULL);calls++;assert(memcmp(&context,&saved,sizeof context)==0);
 context.sessions=sessions+4;memcpy(&saved,&context,sizeof context);assert(natCreateSession(&context)==NULL);calls++;assert(memcmp(&context,&saved,sizeof context)==0);assert(systemTicks==0);
 assert(calls==5898256UL);printf("actual_calls=%lu; first-free/oldest-age/tie oracle and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nat-session-select-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==5898256;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 tick/nonzero protocol partitions, counts 0..4, six free/occupied patterns, equal timestamps and wraparound ages, 256 full context/table patterns, huge declared counts with first-free prefix storage, static const occupied/empty contexts and empty NULL/one-past table pointers. Exact wide modulo first-free/oldest-age/first-tie oracle and complete context/session/tick frames; ASan/UBSan. Actual no-RTOS clock, single-threaded only.'});print(text)
