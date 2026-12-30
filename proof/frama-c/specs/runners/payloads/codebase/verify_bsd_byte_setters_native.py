"""ASan/UBSan checks of actual byte setters and errno helper."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-byte-setters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(unsigned seed=0;seed<4096;seed++){
  int_t inputs[]={(int_t)seed,-1-(int_t)seed,INT_MAX-(int_t)seed,INT_MIN+(int_t)seed};
  for(unsigned input=0;input<4;input++)for(unsigned slot=0;slot<3;slot++)for(unsigned len=0;len<7;len++){
   memset(sockets,seed&255,sizeof sockets);memcpy(expected,sockets,sizeof sockets);
   int_t values[3]={INT_MIN,12345,INT_MAX},wanted[3];values[slot]=inputs[input];memcpy(wanted,values,sizeof values);
   int_t status=sizes[len]<4?SOCKET_ERROR:SOCKET_SUCCESS;
   if(status==SOCKET_SUCCESS)expected[slot].FIELD=(uint8_t)(((int64_t)values[slot]%256+256)%256);else expected[slot].errnoCode=EFAULT;
   assert(FN(&sockets[slot],&values[slot],sizes[len])==status);calls++;
   assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(values,wanted,sizeof values)==0);
  }
 }
 Socket fresh;const int_t value=-1;
 assert(FN(&fresh,&value,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT);calls++;
 assert(FN(&fresh,&value,INT_MAX)==SOCKET_SUCCESS);assert(fresh.FIELD==255 && fresh.errnoCode==EFAULT);calls++;
 assert(calls==344066UL);return calls;
}
'''.replace('FN',t['fn']).replace('FIELD',t['field'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+f'assert(calls=={len(items)*344066}UL);'+r'printf("actual_calls=%lu; actual byte setters and errno helper; signed values/lengths and complete frames passed\n",calls);}'+'\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-byte-setters-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==len(items)*344066
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':344066,'inputs_unchanged':True,'scope':'Original setters and core/bsd_socket_misc.c; ASan/UBSan.4096 seeds in four signed input partitions including INT_MIN/INT_MAX, three object/input positions, seven signed lengths including INT_MIN/INT_MAX, all256 object/old-field patterns, complete Socket/input frames per call, two minimally initialized calls with const input. Signed int64 modulo byte reference. Finite tests, not exhaustive signed input space.'});print(text)
