"""ASan/UBSan actual BSD timeout getters with full timeval/output-array frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';metadata=b/'bsd-timeval-getters-contexts.json';items=json.load(metadata.open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(struct timeval)==8 && sizeof(systime_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed BSD timeval/numeric widths");
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;socklen_t sizes[]={INT_MIN,-1,0,7,8,9,INT_MAX};
 for(uint32_t seed=0;seed<4096;seed++)for(unsigned domain=0;domain<3;domain++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<7;mode++){
  uint32_t input=domain==0?seed:domain==1?(seed<<16)|seed:UINT32_MAX-seed;
  memset(sockets,(unsigned char)seed,sizeof sockets);sockets[slot].timeout=input;memcpy(expected,sockets,sizeof sockets);
  struct timeval output[3],wanted[3];memset(output,(unsigned char)(seed+83),sizeof output);memcpy(wanted,output,sizeof output);
  socklen_t lengths[3]={-7,29,INT_MAX},wantedLengths[3];lengths[slot]=sizes[mode];memcpy(wantedLengths,lengths,sizeof lengths);
  int_t status=sizes[mode]<8?SOCKET_ERROR:SOCKET_SUCCESS;
  if(status==SOCKET_SUCCESS){wanted[slot].tv_sec=input==INFINITE_DELAY?0:(int32_t)((uint64_t)input/1000);wanted[slot].tv_usec=input==INFINITE_DELAY?0:(int32_t)(((uint64_t)input%1000)*1000);wantedLengths[slot]=8;}
  else expected[slot].errnoCode=EFAULT;
  assert(FN(&sockets[slot],&output[slot],&lengths[slot])==status);calls++;
  assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(output,wanted,sizeof output)==0);assert(memcmp(lengths,wantedLengths,sizeof lengths)==0);
 }
 Socket fresh;struct timeval value;socklen_t length=0;fresh.timeout=INFINITE_DELAY;
 assert(FN(&fresh,&value,&length)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && length==0);calls++;
 length=INT_MAX;assert(FN(&fresh,&value,&length)==SOCKET_SUCCESS);assert(value.tv_sec==0 && value.tv_usec==0 && length==8 && fresh.errnoCode==EFAULT);calls++;
 assert(calls==258050UL);return calls;
}
'''.replace('FN',t['fn'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+'assert(calls==516100UL);printf("actual_calls=%lu; original timeval getters/helper, finite/infinite timeouts, signed lengths and full frames passed\\n",calls);}\n';control.write_text(s)
extra={native,control,metadata,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==516100
v.write_json(out/'result.json',{'actual_calls':516100,'per_function':258050,'inputs_unchanged':True,'scope':'Original getters and actual errno helper; ASan/UBSan. 4096 seeds in 3 uint32 timeout partitions including UINT32_MAX infinite-delay sentinel, all 256 object/output byte patterns, 3 output slots, 7 signed lengths, full frames and 2 minimally initialized calls per getter. Mathematical reference uses uint64 division/remainder to compute finite seconds and microseconds.'});print(text)
