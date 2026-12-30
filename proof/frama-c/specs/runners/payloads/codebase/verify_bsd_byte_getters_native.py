"""ASan/UBSan checks of actual BSD byte-valued option getters and errno helper."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-byte-getters-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed signed length and IPv4/IPv6 profile");
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned byte=0;byte<256;byte++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<7;mode++){
  memset(sockets,pattern,sizeof sockets);sockets[slot].FIELD=(uint8_t)byte;memcpy(expected,sockets,sizeof sockets);
  int_t output[3]={INT_MIN,12345,INT_MAX},wanted[3];socklen_t lengths[3]={-7,29,INT_MAX},wantedLengths[3];
  lengths[slot]=sizes[mode];memcpy(wanted,output,sizeof output);memcpy(wantedLengths,lengths,sizeof lengths);
  int_t status=sizes[mode]<4?SOCKET_ERROR:SOCKET_SUCCESS;
  if(status==SOCKET_SUCCESS){wanted[slot]=(int_t)byte;wantedLengths[slot]=4;}
  else expected[slot].errnoCode=EFAULT;
  assert(FN(&sockets[slot],&output[slot],&lengths[slot])==status);calls++;
  assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(output,wanted,sizeof output)==0);assert(memcmp(lengths,wantedLengths,sizeof lengths)==0);
 }
 Socket fresh;int_t value;socklen_t length=0;fresh.FIELD=197;
 assert(FN(&fresh,&value,&length)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && length==0);calls++;
 length=INT_MAX;assert(FN(&fresh,&value,&length)==SOCKET_SUCCESS);assert(value==197 && length==4 && fresh.errnoCode==EFAULT);calls++;
 assert(calls==1376258UL);return calls;
}
'''.replace('FN',t['fn']).replace('FIELD',t['field'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+'assert(calls==8257548UL);printf("actual_calls=%lu; original getters/helper, all byte fields, signed lengths, output positions and full frames passed\\n",calls);}\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==8257548
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':1376258,'inputs_unchanged':True,'scope':'Original getters and core/bsd_socket_misc.c errno helper; ASan/UBSan. All 256 field values crossed with all 256 object byte patterns, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, complete frames, two minimal initialization controls per function.'});print(text)
