"""Exercise actual PPP restart-zero callbacks and retain unresolved INFO tracing."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();records=[]
for x in json.load((b/'ppp-zero-clock-contexts.json').open()):
 out=args.out.resolve()/x['fn'];out.mkdir();profile=run/x['file'].replace('/','__');native=profile/'native-command.txt';command=profile/x['fn']/'command.txt';control=out/'control.c'
 s=r'''#include "SOURCE_FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || PPP_TRACE_LEVEL >= 4 || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires ordinary below-INFO tracing and pinned no-RTOS clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0 && TRACE_LEVEL_INFO==4 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed uint32 clock/counter and INFO threshold");
int main(void) {
 struct {uint32_t left;PppContext context;uint32_t right;} actual,expected;unsigned long calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++) {
  uint32_t tick=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  uint32_t old=mode==0?0:mode==1?UINT32_MAX:mode==2?seed:(seed<<16)|seed;
  memset(&actual,seed%256,sizeof actual);actual.context.FIELD.restartCounter=old;memcpy(&expected,&actual,sizeof actual);expected.context.FIELD.restartCounter=0;expected.context.FIELD.timestamp=tick;systemTicks=tick;
  FUNCTION(&actual.context);calls++;assert(memcmp(&actual,&expected,sizeof actual)==0);assert(systemTicks==tick);
 }
 assert(calls==786432UL);printf("actual_calls=%lu; exact zero/timestamp and complete context/guard/clock frames passed\n",calls);
}
'''
 for key,value in [('SOURCE_FILE',x['file']),('FIELD',x['field']),('FUNCTION',x['fn'])]:s=s.replace(key,value)
 control.write_text(s);extra={native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',b/'ppp-zero-clock-contexts.json'}|set((profile/x['fn']/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','--param=asan-globals=0','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
  a=shlex.split(command.read_text());a=a[:a.index('-then')];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DPPP_TRACE_LEVEL=4';a+=['-print','-ocode',str(out/'trace-parsed.c')];v.command_run(a,out,'trace-parse');s=(out/'trace-parsed.c').read_text();f=next(q for q in inventory.definitions(s) if q['name']==x['fn']);start=s.rfind('/*@',0,f['start']);spec=s[start:f['start']];body=s[f['body_start']:f['end']];assert 'terminates \\false;' in spec and 'exits \\true;' in spec and 'requires' not in spec and 'assigns' not in spec;assert 'fprintf(' in body and 'osSuspendAllTasks(' in body and 'osResumeAllTasks(' in body
  a=shlex.split(native.read_text());a.insert(1,'-DPPP_TRACE_LEVEL=4');v.command_run(a,out,'trace-native');a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-ppp-zero-clock-next/before'/x['file']);two=subprocess.check_output(a,cwd=r);assert one==two
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==786432;record={'function':x['fn'],'actual_calls':int(m[1]),'inputs_unchanged':True,'trace_native_preprocessing_identical':True,'trace_unresolved_contract_selected':True,'trace_calls_retained':True,'scope':'Three uint32 tick partitions, four old-counter patterns, 256 full context/guard patterns. Exact zero/timestamp and complete context/guard/global-clock frames, ASan stack/heap instrumentation plus UBSan, with ASan global instrumentation disabled to permit garbage collection of unused callback tables; actual pinned no-RTOS clock. INFO tracing parse/native preprocessing and open contract checked separately; logging effects not certified. No asynchronous-time claim.'};v.write_json(out/'result.json',record);records.append(record);print(x['fn'],text,flush=True)
v.write_json(args.out.resolve()/'result.json',{'actual_calls':sum(x['actual_calls'] for x in records),'functions':records})
