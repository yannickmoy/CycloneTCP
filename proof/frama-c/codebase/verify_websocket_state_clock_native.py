"""Exercise WebSocket state/time/substate resets linked with the actual pinned no-RTOS clock."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();items=json.load((b/'websocket-state-clock-contexts.json').open());records=[]
for x in items:
 out=args.out.resolve()/x['fn'];out.mkdir();profile=run/x['file'].replace('/','__');native=profile/'native-command.txt';control=out/'control.c'
 s=r'''#include "SOURCE_FILE"
 #include <assert.h>
 #include <stdint.h>
 #include <stdio.h>
 #include <string.h>
 #if !defined(USE_NO_RTOS) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
 #error This review requires the pinned default no-RTOS clock body
 #endif
 _Static_assert(sizeof(systime_t)==4 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed uint32 identity clock conversion");
 int main(void) {
  CONTEXT_TYPE context,expected;unsigned long calls=0;
  for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++) {
   uint32_t state=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
   uint32_t tick=mode==0?0:mode==1?UINT32_MAX:mode==2?seed:(seed<<16)|seed;
 '''
 s+='  memset(&context,seed%256,sizeof context);memcpy(&expected,&context,sizeof context);\n  expected.'+'state'+'=('+x['type']+')state;expected.timestamp=tick;expected.txContext.state=WS_SUB_STATE_INIT;expected.rxContext.state=WS_SUB_STATE_INIT;systemTicks=tick;\n  '+x['fn']+'(&context,('+x['type']+')state);calls++;\n  assert(memcmp(&context,&expected,sizeof context)==0);assert(systemTicks==tick);\n'
 s+=' }\n assert(calls==786432UL);printf("actual_calls=%lu; full-width states and ticks, exact state/time/substate values and complete frames passed\\n",calls);\n}\n';s=s.replace('SOURCE_FILE',x['file']).replace('CONTEXT_TYPE',x['context']);control.write_text(s)
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'websocket-state-clock-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
 try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==786432;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'function':x['fn'],'inputs_unchanged':True,'scope':'Three uint32 state partitions, zero/max/low/repeated-word ticks, 256 full context patterns. Actual Common/os_port_none.c with host backends disabled; exact main state/time and reset TX/RX substates, complete context/global-tick frames in a single-threaded native run. ASan/UBSan. No asynchronous-update claim.'});print(text)
 records.append(json.load((out/'result.json').open()))
v.write_json(args.out.resolve()/'result.json',{'actual_calls':sum(x['actual_calls'] for x in records),'functions':records})
