"""Native unchanged-state checks. A linker trap detects forbidden dispatch; no changed-state behavior is claimed."""
import argparse,pathlib,json,sys,shlex,subprocess,re,signal
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed signed boolean representation");
void __wrap_netProcessLinkChange(NetInterface *interface){(void)interface;fputs("UNEXPECTED_LINK_DISPATCH\n",stderr);abort();}
static NetContext context,expected_context;
static NetInterface interface,expected_interface;
static const NetContext readonly_context={0};
static unsigned long calls;
static void check(int state,unsigned seed){
 memset(&context,seed,sizeof context);memcpy(&expected_context,&context,sizeof context);
 memset(&interface,seed+1,sizeof interface);interface.netContext=&context;interface.linkState=state;memcpy(&expected_interface,&interface,sizeof interface);
 assert(netSetLinkState(&interface,state)==NO_ERROR);calls++;
 assert(!memcmp(&context,&expected_context,sizeof context) && !memcmp(&interface,&expected_interface,sizeof interface));
 interface.netContext=(NetContext *)&readonly_context;memcpy(&expected_interface,&interface,sizeof interface);
 assert(netSetLinkState(&interface,state)==NO_ERROR && !memcmp(&interface,&expected_interface,sizeof interface));calls++;
 const NetInterface readonly_interface={.netContext=(NetContext *)&readonly_context,.linkState=state,.id=43};
 assert(netSetLinkState((NetInterface *)&readonly_interface,state)==NO_ERROR && readonly_interface.linkState==state && readonly_interface.id==43);calls++;
 assert(netSetLinkState(NULL,state)==ERROR_INVALID_PARAMETER);calls++;
}
int main(int argc,char **argv){
 (void)argv;
 if(argc>1){interface.netContext=&context;interface.linkState=0;netSetLinkState(&interface,1);return 3;}
 for(uint32_t bits=0;bits<65536;bits++){uint32_t n=bits*65537U;int state=n<=INT32_MAX?(int)n:-1-(int)(UINT32_MAX-n);check(state,bits);}
 const int edges[]={INT32_MIN,INT32_MIN+1,-17,-1,0,1,INT32_MAX-1,INT32_MAX};
 for(unsigned k=0;k<8;k++)check(edges[k],k);
 NetContext partial;NetInterface partial_interface;partial_interface.netContext=&partial;partial_interface.linkState=-23;
 assert(netSetLinkState(&partial_interface,-23)==NO_ERROR && partial_interface.linkState==-23);calls++;
 assert(calls==262177UL);printf("actual_calls=%lu; null, full signed states, readonly objects, partial contexts and complete frames passed; dispatch trap never reached\n",calls);
}
''');extra={src,pathlib.Path(__file__),control,run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-Wl,--wrap=netProcessLinkChange','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=262177;' in (w/'run.log').read_text()
 # The trap must detect an actual changed-state call, not silently vanish at link time.
 a=[str(w/'control'),'expect-dispatch'];v.write_json(w/'trap-control-command.json',a);result=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=10);(w/'trap-control.log').write_text(result.stdout);assert result.returncode==-signal.SIGABRT and 'UNEXPECTED_LINK_DISPATCH' in result.stdout;v.write_json(w/'result.json',{'actual_calls':262177,'unexpected_dispatch_trap_reached':False,'trap_negative_control':{'returncode':result.returncode,'expected_signal':'SIGABRT'},'scope':'Actual unchanged target and no-RTOS lock bodies; linker trap replaces only forbidden netProcessLinkChange branch. No native guarantee for dispatch behavior.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
