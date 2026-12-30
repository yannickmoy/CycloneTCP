"""Compare actual MIB decoders with an arithmetic oracle, including overlapping storage."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mibs__mib_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stddef.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer profile");
typedef struct { uint8_t oid[12],data[12];size_t pos,len; } State;
static unsigned long count[2];
static uint8_t *destination(State *s,unsigned layout){
 if(layout<4)return s->data+layout;
 if(layout<8)return s->oid+layout-4;
 if(layout==8)return (uint8_t *)&s->pos;
 return (uint8_t *)&s->len;
}
static error_t number(State *s,size_t size,uint32_t *value){
 size_t begin=s->pos;if(begin>=size)return ERROR_INSTANCE_NOT_FOUND;
 if(s->oid[begin]==128)return ERROR_INVALID_SYNTAX;
 uint64_t accumulator=0;
 for(size_t p=begin;p<size;p++){
  if(accumulator>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;
  accumulator=accumulator*128+s->oid[p]%128;
  if(s->oid[p]<128){s->pos=p+1;*value=(uint32_t)accumulator;return NO_ERROR;}
 }
 return ERROR_INVALID_SYNTAX;
}
static error_t reference(State *s,size_t size,size_t cap,int implied,unsigned layout,int string,int length_alias){
 uint32_t wanted=0,value;error_t e;uint8_t *output=destination(s,layout);
 if(!implied){e=number(s,size,&wanted);if(e)return e;}
 size_t written=0;
 while(implied?s->pos<size:written<wanted){
  e=number(s,size,&value);if(e)return e;
  if(value>255 || written>=cap)return ERROR_INSTANCE_NOT_FOUND;
  output[written]=(uint8_t)value;written++;
 }
 if(string)output[written]=0;else if(length_alias)s->pos=written;else s->len=written;
 return NO_ERROR;
}
static void check(State *s,size_t size,size_t cap,int implied,unsigned layout,int string,int length_alias){
 State expected;memcpy(&expected,s,sizeof expected);
 error_t want=reference(&expected,size,cap,implied,layout,string,length_alias);
 uint8_t *output=destination(s,layout);error_t got=string?mibDecodeString(s->oid,size,&s->pos,(char_t *)output,cap,implied):mibDecodeOctetString(s->oid,size,&s->pos,output,cap,length_alias?&s->pos:&s->len,implied);
 assert(got==want);assert(memcmp(s,&expected,sizeof expected)==0);count[string]++;
}
int main(void){
 State s;int modes[]={0,1,-1};
 for(unsigned word=0;word<65536;word++)for(size_t n=0;n<=2;n++)for(size_t cap=0;cap<=2;cap++)for(unsigned m=0;m<3;m++)for(int string=0;string<2;string++){
  memset(&s,word%256,sizeof s);s.oid[0]=(uint8_t)(word/256);s.oid[1]=(uint8_t)word;s.pos=0;s.len=SIZE_MAX;check(&s,n,cap,modes[m],0,string,0);
 }
 const uint8_t cases[][12]={{0},{1,0},{2,65,66},{3,65,66},{1,129,127},{1,130,0},{1,128},{1,129},{143,255,255,255,127},{144,128,128,128,0},{1,129,128,128,128,0},{2,1,2}};
 const size_t caps[]={0,1,2,7,UINT32_MAX,SIZE_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned c=0;c<sizeof cases/sizeof cases[0];c++)for(unsigned p=0;p<4;p++)for(unsigned ci=0;ci<6;ci++)for(unsigned m=0;m<3;m++)for(int string=0;string<2;string++){
  memset(&s,seed,sizeof s);memcpy(s.oid,cases[c],12);s.pos=(size_t[]){0,1,12,SIZE_MAX}[p];s.len=SIZE_MAX;check(&s,3,caps[ci],modes[m],0,string,0);
 }
 // Short bounded inputs keep all overlapping destinations inside their objects.
 for(unsigned seed=0;seed<256;seed++)for(unsigned layout=0;layout<10;layout++)for(unsigned m=0;m<3;m++)for(int string=0;string<2;string++)for(int alias=0;alias<2;alias++){
  memset(&s,seed,sizeof s);s.oid[0]=1;s.oid[1]=(uint8_t)seed;s.pos=0;s.len=SIZE_MAX;check(&s,2,1,modes[m],layout,string,alias);
 }
 // Five-byte length and malformed sub-identifiers, with all cursor positions.
 for(unsigned c=0;c<sizeof cases/sizeof cases[0];c++)for(size_t n=0;n<=12;n++)for(size_t pos=0;pos<=12;pos++)for(size_t cap=0;cap<=3;cap++)for(int string=0;string<2;string++){
  memset(&s,173,sizeof s);memcpy(s.oid,cases[c],12);s.pos=pos;s.len=99;check(&s,n,cap,0,0,string,0);
 }
 static const size_t beyond=SIZE_MAX;size_t len;assert(mibDecodeOctetString(NULL,0,(size_t *)&beyond,NULL,SIZE_MAX,&len,-1)==NO_ERROR && len==0);count[0]++;
 char_t terminator;assert(mibDecodeString(NULL,0,(size_t *)&beyond,&terminator,0,1)==NO_ERROR && terminator==0);count[1]++;
 static const uint8_t malformed[]={128};static const size_t zero=0;
 assert(mibDecodeOctetString(malformed,1,(size_t *)&zero,NULL,SIZE_MAX,NULL,0)==ERROR_INVALID_SYNTAX);count[0]++;
 assert(mibDecodeString(malformed,1,(size_t *)&zero,NULL,SIZE_MAX,0)==ERROR_INVALID_SYNTAX);count[1]++;
 uint8_t valid[]={2,65,66},fresh[2];size_t pos=0;assert(mibDecodeOctetString(valid,3,&pos,fresh,2,&len,0)==NO_ERROR && len==2 && fresh[0]==65 && fresh[1]==66);count[0]++;
 char_t fresh_string[3];pos=0;assert(mibDecodeString(valid,3,&pos,fresh_string,2,0)==NO_ERROR && fresh_string[0]==65 && fresh_string[1]==66 && fresh_string[2]==0);count[1]++;
 printf("octet_calls=%lu string_calls=%lu total=%lu\n",count[0],count[1],count[0]+count[1]);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
m=re.search(r'octet_calls=(\d+) string_calls=(\d+) total=(\d+)',(out/'run.log').read_text());assert m;v.write_json(out/'result.json',{'octet_calls':int(m[1]),'string_calls':int(m[2]),'actual_calls':int(m[3]),'inputs_unchanged':True,'scope':'Actual MIB/OID bodies, arithmetic base128 oracle and whole-object byte frames. Exhaustive two-byte inputs; full-capacity/cursor boundaries; explicit/implied modes; malformed, truncated and overflow encodings; in-place and offset output, cursor bytes, output-length bytes and pos/dataLen alias. Readonly malformed cursors, NULL unused outputs and minimally initialized successes.'});print((out/'run.log').read_text())
