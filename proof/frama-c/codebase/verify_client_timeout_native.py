"""Exercise five actual non-RTOS client timeout predicates and clock bodies."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();records=[]
for x in json.load((b/'client-timeout-contexts.json').open()):
 out=args.out.resolve()/x['fn'];out.mkdir();profile=run/x['file'].replace('/','__');native=profile/'native-command.txt';control=out/'control.c'
 s=r'''#include "SOURCE_FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || NET_RTOS_SUPPORT != DISABLED || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires actual non-RTOS timeout branch and pinned clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(int32_t)==4 && INT32_MIN==(-INT32_MAX-1) && OS_SYSTICKS_TO_MS(123)==123,"Reviewed uint32 clock and signed comparison layout");
int main(void) {
 CONTEXT_TYPE context,saved;unsigned long calls=0;
 const uint32_t deltas[]={0,UINT32_MAX,UINT32_C(0x7FFFFFFF),UINT32_C(0x80000000)};
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++)for(unsigned edge=0;edge<4;edge++) {
  uint32_t stamp=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  uint32_t timeout=mode==0?0:mode==1?UINT32_MAX:mode==2?seed:(seed<<16)|seed;
  uint64_t deadline=((uint64_t)stamp+timeout)%UINT64_C(4294967296);
  uint32_t tick=(uint32_t)((deadline+deltas[edge])%UINT64_C(4294967296));
  uint64_t difference=((uint64_t)tick+UINT64_C(4294967296)-deadline)%UINT64_C(4294967296);
  error_t wanted=difference<UINT64_C(2147483648)?ERROR_TIMEOUT:ERROR_WOULD_BLOCK;
  memset(&context,seed%256,sizeof context);context.STAMP_FIELD=stamp;context.TIMEOUT_FIELD=timeout;memcpy(&saved,&context,sizeof context);systemTicks=tick;
  assert(FUNCTION(&context)==wanted);calls++;assert(memcmp(&context,&saved,sizeof context)==0);assert(systemTicks==tick);
 }
 static const CONTEXT_TYPE readonly={.STAMP_FIELD=UINT32_MAX,.TIMEOUT_FIELD=1};
 for(unsigned edge=0;edge<4;edge++){systemTicks=deltas[edge];assert(FUNCTION((CONTEXT_TYPE *)&readonly)==(deltas[edge]<UINT32_C(0x80000000)?ERROR_TIMEOUT:ERROR_WOULD_BLOCK));calls++;assert(systemTicks==deltas[edge]);}
 assert(calls==3145732UL);printf("actual_calls=%lu; wraparound/signed-boundary oracle and complete context/tick frames passed\n",calls);
}
'''
 for key,value in [('SOURCE_FILE',x['file']),('CONTEXT_TYPE',x['context']),('STAMP_FIELD',x['stamp']),('TIMEOUT_FIELD',x['timeout']),('FUNCTION',x['fn'])]:s=s.replace(key,value)
 control.write_text(s);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'client-timeout-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
 try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==3145732;record={'function':x['fn'],'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 start partitions, four timeout patterns (zero/MAX/low/repeated word), four sampled-clock offsets from modulo deadline (0/MAX/2^31-1/2^31), 256 full context patterns and four actual static const cases. Exact uint64 modulo/sign-threshold oracle, complete context/tick frames; ASan/UBSan. Actual non-RTOS branch and pinned clock, single-threaded only.'};v.write_json(out/'result.json',record);records.append(record);print(x['fn'],text,flush=True)
v.write_json(args.out.resolve()/'result.json',{'actual_calls':sum(x['actual_calls'] for x in records),'functions':records})
