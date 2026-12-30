"""Check LLDP public indexed notifying setters with actual management and no-RTOS mutex bodies."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check enabled indexed notifying setters
#endif
_Static_assert(LLDP_BASIC_TLV_FILTER_ALL==15,"Independent modulo-16 mask oracle");
static unsigned calls;
static void check(unsigned mode,uint_t count,uint_t index,uint32_t value,unsigned pattern) {
 LldpAgentContext context,expected;LldpPortEntry ports[7],expected_ports[7];
 memset(&context,pattern,sizeof context);memset(ports,(pattern+1)%256,sizeof ports);
 context.numPorts=count;context.ports=count?ports:(pattern%2?NULL:ports+7);
 memcpy(&expected,&context,sizeof context);memcpy(expected_ports,ports,sizeof ports);
 error_t want=index<1 || index>count?ERROR_INVALID_PORT:(mode==0 && value>3?ERROR_WRONG_VALUE:NO_ERROR);
 if(want==NO_ERROR){
  if(mode==0)expected_ports[index-1].adminStatus=(LldpAdminStatus)value;
  else expected_ports[index-1].basicTlvFilter=value%16;
  for(unsigned k=count;k>0;k--)expected_ports[k-1].somethingChangedLocal=TRUE;
 }
 error_t result=mode==0?lldpSetAdminStatus(&context,index,(LldpAdminStatus)value):lldpSetBasicTlvFilter(&context,index,(uint8_t)value);calls++;
 assert(result==want);assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(ports,expected_ports,sizeof ports)==0);
 result=mode==0?lldpSetAdminStatus(NULL,index,(LldpAdminStatus)value):lldpSetBasicTlvFilter(NULL,index,(uint8_t)value);calls++;
 assert(result==ERROR_INVALID_PARAMETER);assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(ports,expected_ports,sizeof ports)==0);
}
int main(void) {
 const uint32_t high[]={0,65536,UINT32_MAX-65535};const uint_t indices[]={0,1,2,3,4,UINT32_MAX};const uint_t counts[]={0,1,3,7};
 for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++)for(unsigned k=0;k<6;k++)check(0,3,indices[k],high[part]+low,low%256);
 for(unsigned value=0;value<256;value++)for(unsigned k=0;k<6;k++)for(unsigned n=0;n<4;n++)check(1,counts[n],indices[k],value,value);
 for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++)for(unsigned n=0;n<4;n++)for(unsigned mode=0;mode<2;mode++)check(mode,counts[n],high[part]+low,mode==0?3:255,low%256);
 LldpAgentContext context;LldpPortEntry ports[1];memset(&context,0,sizeof context);memset(ports,0,sizeof ports);context.numPorts=1;context.ports=ports;
 for(unsigned mode=0;mode<2;mode++) {
  error_t result=mode==0?lldpMgmtSetAdminStatus(NULL,0,0,TRUE):lldpMgmtSetBasicTlvFilter(NULL,0,0,TRUE);calls++;assert(result==ERROR_WRITE_FAILED);
  result=mode==0?lldpMgmtSetAdminStatus(&context+1,0,0,TRUE):lldpMgmtSetBasicTlvFilter(&context+1,0,0,TRUE);calls++;assert(result==ERROR_INVALID_PORT);
  result=mode==0?lldpMgmtSetAdminStatus(&context,1,0,FALSE):lldpMgmtSetBasicTlvFilter(&context,1,0,FALSE);calls++;assert(result==NO_ERROR);assert(ports[0].somethingChangedLocal==0);
 }
 assert(calls==5517318);printf("calls=%u; full uint32 index/status partitions, all mask bytes, four counts, NULL companions and full context/table frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['lldp/lldp_mgmt.c','lldp/lldp_misc.c',str(r.parent/'Common/os_port_none.c')]
a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':5517318,'scope':'Actual wrapper, management setter and pinned no-RTOS mutex bodies; three uint32 index/status partitions, all mask bytes, four counts, NULL companions and full context/table frames.'});print((out/'run.log').read_text())
