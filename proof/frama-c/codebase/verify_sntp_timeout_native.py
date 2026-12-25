"""Exercise actual SNTP timeout and retransmission with a wide modular oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'sntp__sntp_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "sntp/sntp_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || NET_RTOS_SUPPORT != DISABLED || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires actual non-RTOS branch and pinned clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(SntpClientState)==4 && (SntpClientState)-1>0 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed uint32 clock/state representation");
int main(void) {
 SntpClientContext context,expected;unsigned long calls=0;
 const uint32_t deltas[]={0,UINT32_MAX,UINT32_C(0x7FFFFFFF),UINT32_C(0x80000000)};
 for(unsigned part=0;part<5;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned overall=0;overall<4;overall++)for(unsigned retry=0;retry<4;retry++) {
  uint32_t interval=part==0?seed:part==1?(seed<<16)|seed:part==2?UINT32_MAX-seed:part==3?UINT32_C(0x80000000)+seed:UINT32_C(0x7FFFFFFF)-seed;
  uint32_t tick=part==0?0:part==1?UINT32_MAX:(seed<<16)|seed;
  uint32_t timeout=(seed<<16)|seed;
  uint64_t deadline=((uint64_t)tick+UINT64_C(4294967296)-deltas[overall])%UINT64_C(4294967296);
  uint64_t retryDeadline=((uint64_t)tick+UINT64_C(4294967296)-deltas[retry])%UINT64_C(4294967296);
  memset(&context,seed%256,sizeof context);context.startTime=(uint32_t)((deadline+UINT64_C(4294967296)-timeout)%UINT64_C(4294967296));context.timeout=timeout;
  context.retransmitStartTime=(uint32_t)((retryDeadline+UINT64_C(4294967296)-interval)%UINT64_C(4294967296));context.retransmitTimeout=interval;context.state=(SntpClientState)(interval^tick);
  memcpy(&expected,&context,sizeof context);error_t wanted;
  if(deltas[overall]<UINT32_C(0x80000000))wanted=ERROR_TIMEOUT;
  else if(deltas[retry]<UINT32_C(0x80000000)) {
   wanted=NO_ERROR;uint64_t doubled=((uint64_t)interval*2)%UINT64_C(4294967296);expected.retransmitTimeout=(systime_t)(doubled<SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT?doubled:SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT);expected.state=SNTP_CLIENT_STATE_SENDING;
  } else wanted=ERROR_WOULD_BLOCK;
  systemTicks=tick;assert(sntpClientCheckTimeout(&context)==wanted);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(systemTicks==tick);
 }
 assert(calls==5242880UL);printf("actual_calls=%lu; priority, signed-boundary expiry, modulo backoff and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'sntp-timeout-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==5242880;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Five uint32 retransmit-interval partitions including both sides of 2^31, four overall and four retry signed-boundary clock offsets, zero/MAX/repeated-word ticks, repeated-word overall timeout, 256 full context patterns and opaque full-width states. uint64 modulo/sign-threshold oracle checks timeout priority, exact modulo doubling then cap, state and complete context/tick frames; ASan/UBSan. Actual non-RTOS branch and pinned clock; single-threaded only.'});print(text)
