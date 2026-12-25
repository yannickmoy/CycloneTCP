"""Exercise the actual PPP state store and preserve unresolved INFO tracing."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ppp__ppp_fsm.c';native=profile/'native-command.txt';command=profile/'pppChangeState/command.txt';control=out/'control.c'
control.write_text(r'''#include "ppp/ppp_fsm.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing profile
#endif
_Static_assert(sizeof(PppState)==4 && (PppState)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0 && TRACE_LEVEL_INFO==4,"Reviewed uint32 state and INFO threshold");
int main(void) {
 struct {uint32_t left;PppFsm fsm;uint32_t right;} actual,expected;unsigned long calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++) {
  uint32_t state=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  memset(&actual,seed%256,sizeof actual);memcpy(&expected,&actual,sizeof actual);expected.fsm.state=state;
  pppChangeState(&actual.fsm,(PppState)state);calls++;assert(memcmp(&actual,&expected,sizeof actual)==0);
 }
 assert(calls==196608UL);printf("actual_calls=%lu; exact full-width state and complete object/guard frames passed\n",calls);
}
''')
extra={native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set((profile/'pppChangeState/interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 a=shlex.split(command.read_text());a=a[:a.index('-then')];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DPPP_TRACE_LEVEL=4';a+=['-print','-ocode',str(out/'trace-parsed.c')];v.command_run(a,out,'trace-parse');s=(out/'trace-parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='pppChangeState');start=s.rfind('/*@',0,f['start']);spec=s[start:f['start']];body=s[f['body_start']:f['end']];assert 'terminates \\false;' in spec and 'exits \\true;' in spec and 'requires' not in spec and 'assigns' not in spec;assert 'fprintf(' in body and 'osSuspendAllTasks(' in body and 'osResumeAllTasks(' in body
 a=shlex.split(native.read_text());a.insert(1,'-DPPP_TRACE_LEVEL=4');v.command_run(a,out,'trace-native');a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-ppp-state-next/before/ppp/ppp_fsm.c');two=subprocess.check_output(a,cwd=r);assert one==two
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==196608;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'trace_native_preprocessing_identical':True,'trace_unresolved_contract_selected':True,'trace_calls_retained':True,'scope':'Three uint32 state partitions, 256 full FSM/guard byte patterns, exact full state and complete object/guard frames. ASan/UBSan. INFO tracing parse/native preprocessing and open contract checked separately; logging effects not certified.'});print(text)
