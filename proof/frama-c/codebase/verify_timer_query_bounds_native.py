"""Validate wraparound timer calculations against a wide numeric oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__net_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/net_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4 && sizeof(bool_t)==4 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed integer clock/flag profile");
static const NetTimer fixed={.running=FALSE};
int main(void) {
 NetTimer timer,before;unsigned long calls=0;const int flags[]={0,1,-1,INT_MIN,INT_MAX};const uint64_t modulus=UINT64_C(1)<<32;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned flag=0;flag<5;flag++)for(unsigned mode=0;mode<4;mode++) {
  uint32_t tick=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  uint32_t start=mode==0?tick:mode==1?tick-1U:mode==2?tick+1U:tick+0x80000000U;
  uint32_t interval=mode==0?0:mode==1?1:mode==2?UINT32_MAX:(seed<<16)|seed;
  memset(&timer,seed%256,sizeof timer);timer.running=flags[flag];timer.startTime=start;timer.interval=interval;memcpy(&before,&timer,sizeof timer);systemTicks=tick;
  uint64_t elapsed=((uint64_t)tick+modulus-start)%modulus;
  unsigned expired=(flags[flag]!=0 && elapsed>=interval);
  uint32_t remaining=(flags[flag]!=0 && elapsed<interval)?(uint32_t)((uint64_t)interval-elapsed):0;
  assert(netTimerExpired(&timer)==(bool_t)expired);calls++;assert(memcmp(&timer,&before,sizeof timer)==0 && systemTicks==tick);
  assert(netGetRemainingTime(&timer)==remaining);calls++;assert(memcmp(&timer,&before,sizeof timer)==0 && systemTicks==tick);
 }
 assert(netTimerExpired((NetTimer *)&fixed)==FALSE);calls++;
 assert(netGetRemainingTime((NetTimer *)&fixed)==0);calls++;
 assert(calls==7864322UL);printf("actual_calls=%lu; wraparound arithmetic, signed flags, read-only timers and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==7864322;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':{'netTimerExpired':3932161,'netGetRemainingTime':3932161},'inputs_unchanged':True,'scope':'Three uint32 tick partitions, five signed running flags, equal/before/after/half-range start cases with zero/one/max/full-width intervals, 256 object patterns and static const stopped timers. Wide uint64 modulo elapsed-time oracle checks exact results in single-threaded calls, complete timer/global-tick frames. Actual Common no-RTOS clock. ASan/UBSan.'});print(text)
