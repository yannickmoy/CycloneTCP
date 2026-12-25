"""Exercise actual LLDP initializer/transition bodies, including inactive opaque contexts."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();work=args.out.resolve();work.mkdir();results=[]
for item in json.load((b/'lldp-fsm-init-contexts.json').open()):
 file,fn=item['file'],item['fn'];out=work/fn;out.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=out/'control.c'
 source=r'''
#include "@@FILE@@"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#if LLDP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG
#error Native controls exclude debug output
#endif
_Static_assert(sizeof(@@TYPE@@)==4 && (@@TYPE@@)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed enum and flag widths");
int main(void) {
 const bool_t enables[]={0,1,-1,INT_MIN,INT_MAX,2,-2,0x40000000};
 const uint32_t states[]={0,1,2,7,42,UINT32_MAX};
 unsigned calls=0;
 for(unsigned e=0;e<8;e++)for(unsigned s=0;s<6;s++)for(unsigned pattern=0;pattern<16;pattern++)
 for(unsigned kind=0;kind<(e==0?3:1);kind++) {
  LldpAgentContext context,expectedContext;
  LldpPortEntry port,expectedPort;
  memset(&context,pattern*17,sizeof context);memset(&port,pattern*17,sizeof port);
  port.context=kind==0?&context:kind==1?NULL:&context+1;
  port.@@FIELD@@=states[s];port.portEnabled=enables[e];
  for(unsigned repeat=0;repeat<2;repeat++) {
   @@BEFORE_REPEAT@@
   memcpy(&expectedPort,&port,sizeof port);memcpy(&expectedContext,&context,sizeof context);
   expectedPort.@@FIELD@@=@@INITIAL@@;
   @@EXPECTED_FLAG@@
   if(enables[e])expectedContext.busy=TRUE;
   @@FUNCTION@@(&port);calls++;
   assert(memcmp(&port,&expectedPort,sizeof port)==0);
   assert(memcmp(&context,&expectedContext,sizeof context)==0);
  }
 }
 assert(calls==1920);
 printf("@@FUNCTION@@ calls=%u; full object frames, signed flags, state boundaries and inactive NULL/one-past contexts passed\n",calls);
}
'''
 for key,value in {'FILE':file,'TYPE':item['type'],'FIELD':item['state'],'INITIAL':item['initial'],'FUNCTION':fn,'BEFORE_REPEAT':'if(repeat)port.somethingChangedLocal=-1;' if item['tx'] else '', 'EXPECTED_FLAG':'expectedPort.somethingChangedLocal=FALSE;' if item['tx'] else ''}.items():source=source.replace('@@'+key+'@@',value)
 assert '@@' not in source;control.write_text(source)
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=item['units'];a+=['-O2','-flto','-fwhole-program','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
 try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;result={'function':fn,'inputs_unchanged':True,'actual_calls':1920,'scope':'Actual initializer and transition C, plus actual TX initialization procedure; closed native test executable with LTO removes unreachable other state actions. No helper stubs.'};v.write_json(out/'result.json',result);results.append(result);print((out/'run.log').read_text(),flush=True)
v.write_json(work/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results)})
