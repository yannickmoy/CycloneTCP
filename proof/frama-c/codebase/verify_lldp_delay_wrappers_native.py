"""Check LLDP public delay setters with actual management and no-RTOS mutex bodies."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "lldp/lldp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check enabled delay setters
#endif
static unsigned calls;
int main(void) {
 LldpAgentContext context,expected;error_t result,want;
 const uint32_t high[]={0,65536,UINT32_MAX-65535};
 for(unsigned mode=0;mode<2;mode++) {
  result=mode==0?lldpMgmtSetReinitDelay(NULL,0,TRUE):lldpMgmtSetTxDelay(NULL,0,TRUE);calls++;assert(result==ERROR_WRITE_FAILED);
  result=mode==0?lldpMgmtSetReinitDelay(&context+1,0,TRUE):lldpMgmtSetTxDelay(&context+1,0,TRUE);calls++;assert(result==ERROR_WRONG_VALUE);
  result=mode==0?lldpMgmtSetReinitDelay(&context+1,LLDP_MIN_REINIT_DELAY,FALSE):lldpMgmtSetTxDelay(&context+1,LLDP_MIN_TX_DELAY,FALSE);calls++;assert(result==NO_ERROR);
 }
 for(unsigned mode=0;mode<2;mode++)for(unsigned upper=0;upper<3;upper++)for(unsigned low=0;low<=65535;low++) {
  uint_t value=high[upper]+low;memset(&context,low%256,sizeof context);memcpy(&expected,&context,sizeof context);
  unsigned minimum=mode==0?LLDP_MIN_REINIT_DELAY:LLDP_MIN_TX_DELAY;
  unsigned maximum=mode==0?LLDP_MAX_REINIT_DELAY:LLDP_MAX_TX_DELAY;
  int valid=value>=minimum && value<=maximum;want=valid?NO_ERROR:ERROR_WRONG_VALUE;
  if(valid){if(mode==0)expected.reinitDelay=value;else expected.txDelay=value;}
  result=mode==0?lldpSetReinitDelay(&context,value):lldpSetTxDelay(&context,value);calls++;
  assert(result==want);assert(memcmp(&context,&expected,sizeof context)==0);
  result=mode==0?lldpSetReinitDelay(NULL,value):lldpSetTxDelay(NULL,value);calls++;
  assert(result==ERROR_INVALID_PARAMETER);assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(calls==786438);printf("calls=%u; range oracle, three uint32 partitions, NULL paths and full context frames, actual no-RTOS helpers passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['lldp/lldp_mgmt.c',str(r.parent/'Common/os_port_none.c')]
a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':786438,'scope':'Actual wrapper, management setter and pinned no-RTOS mutex bodies; three uint32 partitions of 65536 values per wrapper and NULL companion calls, full context frames.'});print((out/'run.log').read_text())
