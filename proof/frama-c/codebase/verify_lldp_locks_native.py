"""Check actual LLDP management wrappers with the pinned no-RTOS mutex implementation."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_mgmt.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp_mgmt.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef _OS_PORT_NONE_H
#error This test requires the pinned no-RTOS backend
#endif
_Static_assert(sizeof(OsMutex)==4 && sizeof(uint_t)==4,"Reviewed scalar mutex stub");
int main(void){
 unsigned long calls=0;LldpAgentContext contexts[3],saved[3];
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned slot=0;slot<3;slot++)for(unsigned operation=0;operation<2;operation++)for(unsigned repetition=0;repetition<2;repetition++){
  memset(contexts,pattern,sizeof contexts);memcpy(saved,contexts,sizeof contexts);if(operation)lldpMgmtUnlock(&contexts[slot]);else lldpMgmtLock(&contexts[slot]);calls++;assert(memcmp(contexts,saved,sizeof contexts)==0);
 }
 LldpAgentContext unwritten;lldpMgmtLock(&unwritten);calls++;lldpMgmtUnlock(&unwritten);calls++;
 static const LldpAgentContext readonlyContext={0};lldpMgmtLock((LldpAgentContext *)&readonlyContext);calls++;lldpMgmtUnlock((LldpAgentContext *)&readonlyContext);calls++;
 assert(calls==3076UL);printf("actual_calls=%lu; actual no-RTOS wrappers/helpers, all byte patterns across three context positions, full frames, unwritten and read-only contexts passed\n",calls);
}
''')
helper=r.parent/'Common/os_port_none.c';extra={native,control,helper,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':3076,'scope':'Actual LLDP wrappers linked with pinned Common/os_port_none.c, without replacement stubs. All 256 byte patterns, three context positions, both functions and two repetitions (3072); unwritten and actual read-only contexts (four). Full array byte frames. ASan/UBSan. Only the no-effects no-RTOS backend is covered; no synchronization or other RTOS claim.'});print((out/'run.log').read_text())
