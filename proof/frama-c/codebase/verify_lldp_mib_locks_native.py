"""Check actual LLDP management wrappers with the pinned no-RTOS mutex implementation."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mibs__lldp_mib_impl.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mibs/lldp_mib_impl.c"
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
  memset(contexts,pattern,sizeof contexts);memcpy(saved,contexts,sizeof contexts);lldpMibBase.lldpAgentContext=&contexts[slot];LldpMibBase savedBase;memcpy(&savedBase,&lldpMibBase,sizeof savedBase);if(operation)lldpMibUnlock();else lldpMibLock();assert(lldpMibBase.lldpAgentContext==&contexts[slot]);assert(memcmp(&savedBase,&lldpMibBase,sizeof savedBase)==0);calls++;assert(memcmp(contexts,saved,sizeof contexts)==0);
 }
 LldpAgentContext unwritten;lldpMibBase.lldpAgentContext=&unwritten;lldpMibLock();calls++;lldpMibUnlock();assert(lldpMibBase.lldpAgentContext==&unwritten);calls++;
 static const LldpAgentContext readonlyContext={0};lldpMibBase.lldpAgentContext=(LldpAgentContext *)&readonlyContext;lldpMibLock();calls++;lldpMibUnlock();assert(lldpMibBase.lldpAgentContext==&readonlyContext);calls++;
 const LldpAgentContext readonlyUnwritten;lldpMibBase.lldpAgentContext=(LldpAgentContext *)&readonlyUnwritten;lldpMibLock();calls++;lldpMibUnlock();calls++;assert(lldpMibBase.lldpAgentContext==&readonlyUnwritten);
 assert(calls==3078UL);printf("actual_calls=%lu; actual no-RTOS wrappers/helpers, all byte patterns across three context positions, full frames, unwritten and read-only contexts passed\n",calls);
}
''')
# ASan global metadata retains the module's unrelated callback table and its link
# dependencies. Compile the exact actual base-object declaration as an isolated
# fixture, retaining default ASan global instrumentation on the tested object.
module=r/'mibs/lldp_mib_module.c';declarations=re.findall(r'^LldpMibBase lldpMibBase;\s*$',module.read_text(),re.M);assert len(declarations)==1
base_object=out/'base-object.c';base_object.write_text('#include "core/net.h"\n#include "mibs/lldp_mib_module.h"\n#if LLDP_MIB_SUPPORT != ENABLED\n#error LLDP MIB must be enabled\n#endif\n'+declarations[0].strip()+'\n')
v.write_json(out/'base-object.json',{'source':str(module),'source_sha256':v.digest(module),'exact_declaration':declarations[0].strip(),'fixture_sha256':v.digest(base_object),'excluded':'Unrelated MIB callback descriptor constants only; no target or helper function body replaced. ASan global instrumentation retained.'})
helper=r.parent/'Common/os_port_none.c';extra={native,control,helper,module,base_object,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['lldp/lldp_mgmt.c',str(base_object),str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':3078,'scope':'Actual LLDP MIB and management wrapper bodies; identical source-extracted MIB base-object declaration (unrelated callback table excluded); default ASan globals retained; linked with pinned Common/os_port_none.c, without replacement stubs. All 256 byte patterns, three context positions, both functions and two repetitions (3072); unwritten and initialized/unwritten actual read-only contexts (six). Full array byte frames. ASan/UBSan. Only the no-effects no-RTOS backend is covered; no synchronization or other RTOS claim.'});print((out/'run.log').read_text())
