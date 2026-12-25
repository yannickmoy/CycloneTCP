"""ASan/UBSan decoder checks with arithmetic reference and exact read-prefix allocations."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'mib-oid-decode-contexts.json').open()):
 fn,ty=t['fn'],t['type'];raw=fn=='mibDecodeUnsigned32';port=fn=='mibDecodePort';d=out/fn;d.mkdir();profile=run/'mibs__mib_common.c';native=profile/'native-command.txt';control=d/'control.c';arg='&value' if raw else 'NULL'
 body=r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed integer layouts");
static unsigned long calls;
static error_t reference(const uint8_t *o,size_t length,size_t *p,uint32_t *v){
 *v=0;if(*p>=length)return ERROR_INSTANCE_NOT_FOUND;if(o[*p]==128)return ERROR_INVALID_SYNTAX;
 for(size_t k=*p;k<length;k++){
  if(*v>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;
  *v=*v*128+(o[k]%128);
  if(o[k]<128){*p=k+1;return NO_ERROR;}
 }
 return ERROR_INVALID_SYNTAX;
}
static void check(uint8_t *o,size_t length,size_t start){
 struct Output {uint64_t left;TYPE value;uint64_t right;} actual,want;
 memset(&actual,0xa7,sizeof actual);memcpy(&want,&actual,sizeof actual);uint8_t old[16];memcpy(old,o,16);
 size_t pos=start,expected_pos=start;uint32_t decoded;error_t expected=reference(o,length,&expected_pos,&decoded);
 if(PORT && expected==NO_ERROR && decoded>65535)expected=ERROR_INSTANCE_NOT_FOUND;
 if(RAW || expected==NO_ERROR)want.value=(TYPE)decoded;
 error_t got=FUNCTION(o,length,&pos,&actual.value);calls++;
 assert(got==expected && pos==expected_pos && memcmp(&want,&actual,sizeof actual)==0 && memcmp(old,o,16)==0);
}
static unsigned encode(uint32_t value,uint8_t *o){uint8_t tmp[5];unsigned n=0;do{tmp[n++]=(uint8_t)(value%128);value/=128;}while(value);for(unsigned k=0;k<n;k++)o[k]=(uint8_t)(tmp[n-1-k]+(k+1<n?128:0));return n;}
int main(void){
 uint8_t oid[16];unsigned offsets[]={0,1,7};
 for(unsigned pair=0;pair<65536;pair++)for(unsigned slot=0;slot<3;slot++)for(unsigned n=0;n<=6;n++){
  memset(oid,0xa7,sizeof oid);unsigned s=offsets[slot];oid[s]=(uint8_t)(pair/256);oid[s+1]=(uint8_t)pair;oid[s+2]=(uint8_t)(pair*17);oid[s+3]=(uint8_t)(pair/7);oid[s+4]=(uint8_t)(pair*31);oid[s+5]=0;check(oid,s+n,s);
 }
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned which=0;which<2;which++)for(unsigned slot=0;slot<2;slot++)for(unsigned mode=0;mode<3;mode++){
  memset(oid,0x71,sizeof oid);unsigned s=slot?7:0;unsigned n=encode(which?bits:bits*65537U,oid+s);size_t length=s+n+(mode==2?1:0)-(mode==0?1:0);check(oid,length,s);
 }
 const uint32_t edges[]={0,1,127,128,255,16383,16384,2097151,2097152,268435455,268435456,UINT32_MAX-1,UINT32_MAX};
 for(unsigned e=0;e<13;e++)for(unsigned slot=0;slot<3;slot++)for(unsigned n=0;n<=6;n++){memset(oid,0x80,sizeof oid);unsigned s=offsets[slot];encode(edges[e],oid+s);check(oid,s+n,s);}
 TYPE value;size_t pos=SIZE_MAX;assert(FUNCTION(NULL,0,&pos,ERROR_OUTPUT)==ERROR_INSTANCE_NOT_FOUND && pos==SIZE_MAX);calls++;
 const size_t readonly=0;uint8_t malformed[1]={128};assert(FUNCTION(malformed,1,(size_t *)&readonly,ERROR_OUTPUT)==ERROR_INVALID_SYNTAX && readonly==0);calls++;
 uint8_t overflow[5]={144,128,128,128,0};assert(FUNCTION(overflow,5,(size_t *)&readonly,ERROR_OUTPUT)==ERROR_INVALID_SYNTAX && readonly==0);calls++;
 uint8_t *one=malloc(1);assert(one);*one=0;pos=0;assert(FUNCTION(one,SIZE_MAX,&pos,&value)==NO_ERROR && pos==1 && value==0);calls++;
 *one=128;assert(FUNCTION(one,SIZE_MAX,(size_t *)&readonly,ERROR_OUTPUT)==ERROR_INVALID_SYNTAX && readonly==0);calls++;free(one);
 uint8_t *four=malloc(4);assert(four);four[0]=144;four[1]=four[2]=four[3]=128;assert(FUNCTION(four,SIZE_MAX,(size_t *)&readonly,ERROR_OUTPUT)==ERROR_INVALID_SYNTAX && readonly==0);calls++;free(four);
 uint8_t *five=malloc(5);assert(five);five[0]=129;for(unsigned k=1;k<5;k++)five[k]=128;assert(FUNCTION(five,SIZE_MAX,(size_t *)&readonly,ERROR_OUTPUT)==ERROR_INVALID_SYNTAX && readonly==0);calls++;free(five);
 TYPE fresh;uint8_t zero[1]={0};pos=0;assert(FUNCTION(zero,1,&pos,&fresh)==NO_ERROR && pos==1 && fresh==0);calls++;
 EXTRAS
 assert(calls==EXPECTED);printf("actual_calls=%lu; exhaustive byte pairs, valid/truncated integer patterns, boundaries, exact1/4/5byte read-prefix allocations with SIZE_MAX length, readonly error cursors and complete frames\n",calls);
}
''';extras=''
 if port:extras+='uint8_t large[3]={132,128,0};pos=0;assert(FUNCTION(large,3,&pos,NULL)==ERROR_INSTANCE_NOT_FOUND && pos==3);calls++;\n'
 if not raw:extras+='TYPE aliased=0;uint8_t *bytes=(uint8_t *)&aliased;bytes[0]=129;bytes[1]=1;pos=0;assert(FUNCTION(bytes,2,&pos,&aliased)==NO_ERROR && pos==2 && aliased==129);calls++;\n'
 expected=2162961+8+(1 if port else 0)+(0 if raw else 1);body=body.replace('EXTRAS',extras).replace('FUNCTION',fn).replace('ERROR_OUTPUT',arg).replace('TYPE',ty).replace('RAW',str(int(raw))).replace('PORT',str(int(port))).replace('EXPECTED',str(expected));control.write_text(body)
 extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();assert 'actual_calls='+str(expected)+';' in text;res={'function':fn,'actual_calls':expected,'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual wrappers/helper, arithmetic multiply/remainder reference, exhaustive first two bytes at lengths0..6 and offsets0/1/7; every65536 port/repeated-halfword32bit pattern, boundaries, only actual read-prefix storage required. Error outputs/cursors and Index/Port legal input/output aliases retained.'})
