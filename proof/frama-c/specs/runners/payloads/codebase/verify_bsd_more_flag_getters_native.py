"""ASan/UBSan checks of actual BSD enabled socket option option getters and actual errno helper."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c'
items=json.load((b/'bsd-more-flag-getters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_SUPPORT==ENABLED && TCP_SUPPORT==ENABLED && UDP_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed signed length and enabled socket option profile");
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(uint32_t lo=0;lo<65536;lo++)for(unsigned domain=0;domain<3;domain++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<7;mode++){
  memset(sockets,(unsigned char)lo,sizeof sockets);
  uint32_t flags=domain==0?lo:domain==1?(lo<<16)|lo:UINT32_MAX-lo;
  sockets[slot].options=flags;memcpy(expected,sockets,sizeof sockets);
  int_t output[3]={INT_MIN,12345,INT_MAX},wanted[3];socklen_t lengths[3]={-7,29,INT_MAX},wantedLengths[3];
  lengths[slot]=sizes[mode];memcpy(wanted,output,sizeof output);memcpy(wantedLengths,lengths,sizeof lengths);
  int_t status=sizes[mode]<4?SOCKET_ERROR:SOCKET_SUCCESS;
  if(status==SOCKET_SUCCESS){wanted[slot]=(flags&MASK)!=0;wantedLengths[slot]=4;}
  else expected[slot].errnoCode=EFAULT;
  assert(FN(&sockets[slot],&output[slot],&lengths[slot])==status);calls++;
  assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(output,wanted,sizeof output)==0);assert(memcmp(lengths,wantedLengths,sizeof lengths)==0);
 }
 Socket fresh;int_t value;socklen_t length=0;fresh.options=MASK;
 assert(FN(&fresh,&value,&length)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && length==0);calls++;
 length=INT_MAX;assert(FN(&fresh,&value,&length)==SOCKET_SUCCESS);assert(value==TRUE && length==4 && fresh.errnoCode==EFAULT);calls++;
 assert(calls==4128770UL);return calls;
}
'''.replace('FN',t['fn']).replace('MASK',t['mask'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+'assert(calls==24772620UL);printf("actual_calls=%lu; original getters/helper, flags, signed lengths, output positions and full frames passed\\n",calls);}\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==24772620
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':4128770,'inputs_unchanged':True,'scope':'Original getters and core/bsd_socket_misc.c errno helper; ASan/UBSan. 65536 low flag seeds in three uint32 partitions, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, all 256 object byte patterns, complete frames, two minimal initialization controls per function. Finite tests, not exhaustive uint32 proof.'});print(text)
