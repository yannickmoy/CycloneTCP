"""Native checks of RTO clipping, NULL/zero handling, and actual no-RTOS locks."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__tcp.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "core/net.h"
#include "core/tcp.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
 const uint32_t values[]={0,1,99,100,999,1000,1001,3999,4000,4001,59999,60000,60001,UINT32_MAX};
 unsigned successes=0,invalid=0;
 for(unsigned i=0;i<sizeof(values)/sizeof(values[0]);i++) {
  NetInterface interface;NetContext context;
  assert(tcpSetInitialRto(NULL,values[i])==ERROR_INVALID_PARAMETER);invalid++;
  assert(tcpSetInitialRto(&interface+1,0)==ERROR_INVALID_PARAMETER);invalid++;
  assert(tcpSetInitialRto(&interface,0)==ERROR_INVALID_PARAMETER);invalid++;
  interface.netContext=&context;interface.id=12345;
  uint64_t expected=values[i];
  if(expected>TCP_MAX_RTO)expected=TCP_MAX_RTO;
  if(expected<TCP_MIN_RTO)expected=TCP_MIN_RTO;
  error_t error=tcpSetInitialRto(&interface,values[i]);
  if(values[i]==0){assert(error==ERROR_INVALID_PARAMETER);invalid++;}
  else {assert(error==NO_ERROR && interface.initialRto==expected);successes++;}
  assert(interface.netContext==&context && interface.id==12345);
 }
 assert(successes==13 && invalid==43);
 printf("min=%u max=%u success=%u invalid=%u\n",(unsigned)TCP_MIN_RTO,(unsigned)TCP_MAX_RTO,successes,invalid);
}
''');extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);records=[]
for minimum,maximum in [(1000,60000),(100,1000),(1000,1000),(4000,1000)]:
 d=out/(str(minimum)+'-'+str(maximum));d.mkdir();a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-DTCP_MIN_RTO='+str(minimum),'-DTCP_MAX_RTO='+str(maximum)];a+=['core/net.c','../Common/os_port_none.c',str(h),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');records.append({'min':minimum,'max':maximum,'successes':13,'invalid':43});print((d/'run.log').read_text().strip(),flush=True)
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':records,'scope':'Finite native checks of actual min-then-max behavior. Inverted bounds remain compilable and yield the configured minimum; not a claim that both interval bounds hold in that configuration.'});assert before==after
