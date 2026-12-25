"""Check actual BSD numeric getters using explicit mathematical signed projections."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';metadata=b/'bsd-numeric-getters-contexts.json';items=json.load(metadata.open());counts={}
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0 && sizeof(size_t)==8 && sizeof(systime_t)==4 && sizeof(uint_t)==4 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed enabled profile and numeric widths");
'''
for t in items:
 kind=t['kind'];domains=4 if kind=='s32' else 7 if kind=='u64' else 3;count=4096*domains*3*7+2;counts[t['fn']]=count
 if kind=='s32':sample='int_t sample=domain==0?(int_t)seed:domain==1?-1-(int_t)seed:domain==2?INT_MIN+(int_t)seed:INT_MAX-(int_t)seed;';project='int64_t projected=sample;'
 else:
  if kind=='u64':sample='uint64_t cases[]={seed,(uint64_t)seed<<16,(uint64_t)seed<<32,(uint64_t)seed<<48,UINT64_MAX-seed,UINT64_C(0x80000000)+seed,UINT64_C(0x100000000)+seed};size_t sample=(size_t)cases[domain];'
  else:sample='uint32_t sample=domain==0?seed:domain==1?(seed<<16)|seed:UINT32_MAX-seed;'
  if kind=='u32_ms':project='int64_t projected=(uint64_t)sample/1000;'
  else:project='uint64_t low=(uint64_t)sample & UINT32_MAX;int64_t projected=low<=INT32_MAX?(int64_t)low:(int64_t)low-INT64_C(4294967296);'
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];unsigned long calls=0;
 socklen_t sizes[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(uint32_t seed=0;seed<4096;seed++)for(unsigned domain=0;domain<DOMAINS;domain++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<7;mode++){
  SAMPLE
  PROJECT
  memset(sockets,(unsigned char)seed,sizeof sockets);sockets[slot].FIELD=sample;memcpy(expected,sockets,sizeof sockets);
  int_t output[3]={INT_MIN,12345,INT_MAX},wanted[3];socklen_t lengths[3]={-7,29,INT_MAX},wantedLengths[3];
  lengths[slot]=sizes[mode];memcpy(wanted,output,sizeof output);memcpy(wantedLengths,lengths,sizeof lengths);
  int_t status=sizes[mode]<4?SOCKET_ERROR:SOCKET_SUCCESS;
  if(status==SOCKET_SUCCESS){wanted[slot]=(int_t)projected;LENGTH_UPDATE}
  else expected[slot].errnoCode=EFAULT;
  assert(FN(&sockets[slot],&output[slot],&lengths[slot])==status);calls++;
  assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(output,wanted,sizeof output)==0);assert(memcmp(lengths,wantedLengths,sizeof lengths)==0);
 }
 Socket fresh;int_t value;socklen_t length=0;fresh.FIELD=197;
 assert(FN(&fresh,&value,&length)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT && length==0);calls++;
 length=INT_MAX;assert(FN(&fresh,&value,&length)==SOCKET_SUCCESS);assert(value==MINIMAL && length==FINAL_LENGTH && fresh.errnoCode==EFAULT);calls++;
 assert(calls==COUNT);return calls;
}
'''.replace('FN',t['fn']).replace('FIELD',t['field']).replace('DOMAINS',str(domains)).replace('SAMPLE',sample).replace('PROJECT',project).replace('MINIMAL','0' if kind=='u32_ms' else '197').replace('LENGTH_UPDATE','wantedLengths[slot]=4;' if t['updates_length'] else '').replace('FINAL_LENGTH','4' if t['updates_length'] else 'INT_MAX').replace('COUNT',str(count)+'UL')
total=sum(counts.values());assert total==2322444
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+'assert(calls==2322444UL);printf("actual_calls=%lu; original getters/helper, boundary field samples, signed lengths, mathematical cast/division references and full frames passed\\n",calls);}\n';control.write_text(s)
extra={native,control,metadata,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==total
v.write_json(out/'result.json',{'actual_calls':total,'per_function':counts,'inputs_unchanged':True,'scope':'Original getters and actual errno helper; ASan/UBSan. 4096 low seeds with 4 signed-int partitions, 3 uint32 partitions, or 7 size_t partitions including signed-32 conversion boundaries, values above 2^32 and SIZE_MAX; all 256 object byte patterns, 3 output slots, 7 signed lengths, full frames and 2 minimally initialized calls per getter. Expected narrowing values calculated via low32 then signed mathematical projection; timing fields divided by 1000.'});print(text)
