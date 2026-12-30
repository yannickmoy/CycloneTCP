"""ASan/UBSan checks of actual keepalive numeric setters and errno helper."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-keepalive-numeric-setters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(uint_t)==4 && sizeof(systime_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
'''
counts={}
for t in items:
 interval=t['kind']=='interval';count=516099 if interval else 344066;counts[t['fn']]=count
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(unsigned seed=0;seed<4096;seed++){
  int_t inputs[]={(int_t)seed,-1-(int_t)seed,INT_MAX-(int_t)seed,INT_MIN+(int_t)seedEXTRA_INPUTS};
  for(unsigned input=0;input<sizeof(inputs)/sizeof(inputs[0]);input++)for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   memset(sockets,seed&255,sizeof sockets);memcpy(expected,sockets,sizeof sockets);
   int_t values[3]={INT_MIN,12345,INT_MAX},wanted[3];values[slot]=inputs[input];memcpy(wanted,values,sizeof values);
   int_t status=SOCKET_SUCCESS;
   if(sizes[len]<4){status=SOCKET_ERROR;expected[slot].errnoCode=EFAULT;}
   else {
REFERENCE
   }
   assert(FN(&sockets[slot],&values[slot],sizes[len])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);
  }
 }
 Socket fresh;const int_t shortValue=-1;
 assert(FN(&fresh,&shortValue,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT);calls++;
MINIMAL
 assert(calls==COUNTUL);return calls;
}
'''.replace('EXTRA_INPUTS',',INT32_MAX/1000-(int_t)seed,INT32_MAX/1000+(int_t)seed' if interval else '').replace('REFERENCE',r'''    int64_t milliseconds=(int64_t)values[slot]*1000;
    if(milliseconds<0 || milliseconds>INT32_MAX){status=SOCKET_ERROR;expected[slot].errnoCode=EINVAL;}
    else expected[slot].FIELD=(uint32_t)milliseconds;''' if interval else r'''    expected[slot].FIELD=(uint32_t)(((int64_t)values[slot]%INT64_C(4294967296)+INT64_C(4294967296))%INT64_C(4294967296));''').replace('MINIMAL',r''' assert(FN(&fresh,&shortValue,INT_MAX)==SOCKET_ERROR);assert(fresh.errnoCode==EINVAL);calls++;
 const int_t valid=INT32_MAX/1000;assert(FN(&fresh,&valid,INT_MAX)==SOCKET_SUCCESS);assert(fresh.FIELD==2147483000UL && fresh.errnoCode==EINVAL);calls++;''' if interval else r''' assert(FN(&fresh,&shortValue,INT_MAX)==SOCKET_SUCCESS);assert(fresh.FIELD==UINT32_MAX && fresh.errnoCode==EFAULT);calls++;''').replace('COUNT',str(count)).replace('FN',t['fn']).replace('FIELD',t['field'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+f'assert(calls=={sum(counts.values())}UL);'+r'printf("actual_calls=%lu; actual numeric setters and errno helper; signed values/lengths, interval bounds and complete frames passed\n",calls);}'+'\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-keepalive-numeric-setters-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==sum(counts.values())
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':counts,'inputs_unchanged':True,'scope':'Original setters and core/bsd_socket_misc.c; ASan/UBSan.4096 seeds in four signed input partitions including INT_MIN/INT_MAX, plus two partitions around INT32_MAX/1000 for intervals; three object/input positions, seven signed lengths including INT_MIN/INT_MAX, all256 object/old-field patterns, complete Socket/input frames per call, two minimally initialized count calls/three interval calls with const input. Signed int64 multiplication/range reference and modulo2^32 count reference. Finite tests, not exhaustive signed input space.'});print(text)
