"""Exercise actual NAT operations and pinned no-RTOS lock bodies with ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || NAT_TRACE_LEVEL >= 4
#error Requires reviewed no-RTOS and no INFO trace profile
#endif
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4,"Reviewed integer layout");
int main(void) {
 static NetContext net;NetContext net_before;NatContext context,expected;NatSession sessions[4],expected_sessions[4];
 unsigned long starts=0,stops=0;
 memset(&net,0xA5,sizeof net);memcpy(&net_before,&net,sizeof net);
 assert(natStart(NULL)==ERROR_INVALID_PARAMETER);starts++;
 assert(natStop(NULL)==ERROR_INVALID_PARAMETER);stops++;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++) {
  bool_t old=part==0?INT_MIN+(int32_t)seed:part==1?(int32_t)seed-32768:INT_MAX-(int32_t)seed;
  memset(&context,seed%256,sizeof context);context.netContext=&net;context.running=old;
  memcpy(&expected,&context,sizeof context);if(old==0)expected.running=TRUE;
  error_t error=natStart(&context);starts++;
  assert(error==(old==0?NO_ERROR:ERROR_ALREADY_RUNNING));assert(memcmp(&context,&expected,sizeof context)==0);
  for(uint_t count=0;count<=4;count++) {
   memset(&context,seed%256,sizeof context);memset(sessions,(seed+97)%256,sizeof sessions);
   context.netContext=&net;context.running=old;context.numSessions=count;context.sessions=sessions;
   memcpy(&expected,&context,sizeof context);memcpy(expected_sessions,sessions,sizeof sessions);
   expected.running=FALSE;if(old!=0)for(uint_t j=0;j<count;j++)expected_sessions[j].protocol=IPV4_PROTOCOL_NONE;
   error=natStop(&context);stops++;assert(error==NO_ERROR);
   assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(sessions,expected_sessions,sizeof sessions)==0);
  }
  assert(memcmp(&net,&net_before,sizeof net)==0);
 }
 const NatContext already={.netContext=&net,.running=-7};
 const NatContext stopped={.netContext=&net,.running=FALSE};
 assert(natStart((NatContext *)&already)==ERROR_ALREADY_RUNNING);starts++;
 assert(natStop((NatContext *)&stopped)==NO_ERROR);stops++;
 for(unsigned mode=0;mode<2;mode++) {
  memset(&context,0x59,sizeof context);context.netContext=&net;context.running=INT_MIN;context.numSessions=0;context.sessions=mode?sessions+4:NULL;
  memcpy(&expected,&context,sizeof context);expected.running=FALSE;
  assert(natStop(&context)==NO_ERROR);stops++;assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(memcmp(&net,&net_before,sizeof net)==0);
 assert(starts==196610UL && stops==983044UL);
 printf("actual_calls=%lu; starts=%lu; stops=%lu; exact results and complete frames passed\n",starts+stops,starts,stops);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1179654;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':{'natStart':196610,'natStop':983044},'inputs_unchanged':True,'scope':'Three signed running-flag partitions, 256 full context/session patterns, counts 0..4, NULL errors, read-only unchanged contexts and zero-count NULL/one-past session pointers. Exact results, context/session/net frames. Actual netLock/netUnlock and no-RTOS mutex bodies. ASan/UBSan; no concurrency claim.'});print(text)
