"""Validate current object-ID conversion behavior and byte frames; round-trip defect is a separate counterexample."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mibs__mib_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer profile");
typedef struct {uint8_t input[16],output[16];size_t pos,len;} State;
static unsigned long count[2];
static error_t read_number(const uint8_t *in,size_t size,size_t *pos,uint32_t *value){
 size_t begin=*pos;if(begin>=size)return ERROR_INSTANCE_NOT_FOUND;
 if(in[begin]==128)return ERROR_INVALID_SYNTAX;
 uint64_t acc=0;for(size_t k=begin;k<size;k++){
  if(acc>UINT32_MAX/128)return ERROR_INVALID_SYNTAX;
  acc=acc*128+in[k]%128;
  if(in[k]<128){*pos=k+1;*value=(uint32_t)acc;return NO_ERROR;}
 }
 return ERROR_INVALID_SYNTAX;
}
static error_t write_number(uint8_t *out,size_t cap,size_t *pos,uint32_t value){
 size_t n=1;uint64_t power=1;while(value/power>=128){power*=128;n++;}
 if(*pos+n>cap)return ERROR_BUFFER_OVERFLOW;
 for(size_t j=0;j<n;j++){unsigned digit=(unsigned)(value/power)%128;out[*pos+j]=(uint8_t)(digit+(j+1<n?128:0));power/=128;}
 *pos+=n;return NO_ERROR;
}
static error_t ref_encode(State *s,size_t size,size_t cap,int implied,int overlap){
 const uint8_t *in=overlap?s->output:s->input;error_t e;uint32_t nodes=0,value;
 if(!implied){if(size){nodes=2;size_t p=1;while(p<size){e=read_number(in,size,&p,&value);if(e)return e;nodes++;}}
  e=write_number(s->output,cap,&s->pos,nodes);if(e)return e;
 }
 if(size){e=write_number(s->output,cap,&s->pos,in[0]/40);if(e)return e;e=write_number(s->output,cap,&s->pos,in[0]%40);if(e)return e;
  if(s->pos+size-1>cap)return ERROR_BUFFER_OVERFLOW;
  for(size_t j=1;j<size;j++)s->output[s->pos+j-1]=in[j];s->pos+=size-1;
 }
 return NO_ERROR;
}
static error_t ref_decode(State *s,size_t size,size_t cap,int implied,int alias){
 size_t *len=alias?&s->pos:&s->len;*len=0;uint32_t nodes=0,value;error_t e;
 if(!implied){e=read_number(s->input,size,&s->pos,&nodes);if(e)return e;}
 for(size_t k=0;implied?s->pos<size:k<nodes;k++){
  e=read_number(s->input,size,&s->pos,&value);if(e)return e;
  if(k<2){if(value>(k==0?6:39))return ERROR_INVALID_SYNTAX;if(!cap)return ERROR_BUFFER_OVERFLOW;
   if(k==0)s->output[0]=(uint8_t)(value*40);else s->output[0]=(uint8_t)(s->output[0]|value);*len=1;
  }else{e=write_number(s->output,cap,len,value);if(e)return e;}
 }
 return NO_ERROR;
}
static void check(State *s,size_t size,size_t cap,int implied,int decode,int alias){
 State expected;memcpy(&expected,s,sizeof expected);error_t want=decode?ref_decode(&expected,size,cap,implied,alias):ref_encode(&expected,size,cap,implied,alias);
 error_t got=decode?mibDecodeObjectIdentifier(s->input,size,&s->pos,s->output,cap,alias?&s->pos:&s->len,implied):mibEncodeObjectIdentifier(s->output,cap,&s->pos,alias?s->output:s->input,size,implied);
 assert(got==want);assert(memcmp(s,&expected,sizeof expected)==0);count[decode]++;
}
int main(void){
 State s;int modes[]={0,1,-1};
 for(unsigned word=0;word<65536;word++)for(size_t size=0;size<=2;size++)for(size_t cap=0;cap<8;cap++)for(unsigned m=0;m<3;m++)for(int decode=0;decode<2;decode++){
  memset(&s,word%256,sizeof s);s.input[0]=(uint8_t)(word/256);s.input[1]=(uint8_t)word;s.pos=0;s.len=99;check(&s,size,cap,modes[m],decode,0);
 }
 const uint8_t cases[][8]={{0},{1,7},{2,1,8},{2,1,40},{3,1,8,129,0},{48,129,0},{48,128},{48,143,255,255,255,127},{48,144,128,128,128,0}};
 for(unsigned c=0;c<sizeof cases/sizeof cases[0];c++)for(size_t size=0;size<=8;size++)for(unsigned cp=0;cp<6;cp++)for(unsigned m=0;m<3;m++)for(int decode=0;decode<2;decode++)for(unsigned pp=0;pp<3;pp++){
  memset(&s,173,sizeof s);memcpy(s.input,cases[c],8);s.pos=(size_t[]){0,1,3}[pp];s.len=99;size_t cap=(size_t[]){0,1,2,7,16,SIZE_MAX}[cp];check(&s,size,cap,modes[m],decode,0);
 }
 // Empty and one-byte encoder overlap has no positive memcpy extent.
 for(unsigned byte=0;byte<256;byte++)for(size_t size=0;size<=1;size++)for(size_t cap=0;cap<5;cap++)for(unsigned m=0;m<3;m++){
  memset(&s,byte,sizeof s);s.output[0]=(uint8_t)byte;s.pos=0;s.len=99;check(&s,size,cap,modes[m],0,1);
 }
 for(unsigned word=0;word<65536;word++)for(size_t cap=0;cap<=2;cap++)for(unsigned m=0;m<3;m++){
  memset(&s,173,sizeof s);s.input[0]=(uint8_t)(word/256);s.input[1]=(uint8_t)word;s.pos=SIZE_MAX;s.len=99;check(&s,2,cap,modes[m],1,1);
 }
 assert(mibEncodeObjectIdentifier(NULL,SIZE_MAX,NULL,NULL,0,-1)==NO_ERROR);count[0]++;
 static const size_t readonly=0;assert(mibEncodeObjectIdentifier(NULL,0,(size_t *)&readonly,NULL,1,0)==ERROR_BUFFER_OVERFLOW);count[0]++;
 uint8_t unread[2];unread[1]=128;assert(mibEncodeObjectIdentifier(NULL,SIZE_MAX,NULL,unread,2,0)==ERROR_INVALID_SYNTAX);count[0]++;
 size_t alias;assert(mibDecodeObjectIdentifier(NULL,0,&alias,NULL,0,&alias,1)==NO_ERROR && alias==0);count[1]++;
 uint8_t zero[1]={0};assert(mibDecodeObjectIdentifier(zero,1,&alias,NULL,0,&alias,0)==NO_ERROR && alias==1);count[1]++;
 static const uint8_t bad[1]={128};size_t len=99;assert(mibDecodeObjectIdentifier(bad,1,(size_t *)&readonly,NULL,SIZE_MAX,&len,0)==ERROR_INVALID_SYNTAX && len==0);count[1]++;
 printf("encode_calls=%lu decode_calls=%lu total=%lu\n",count[0],count[1],count[0]+count[1]);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
m=re.search(r'encode_calls=(\d+) decode_calls=(\d+) total=(\d+)',(out/'run.log').read_text());assert m;v.write_json(out/'result.json',{'encode_calls':int(m[1]),'decode_calls':int(m[2]),'actual_calls':int(m[3]),'inputs_unchanged':True,'scope':'Actual MIB/OID bodies, arithmetic base128 oracle and whole-object byte frames. Oracle deliberately matches current OR-combination; separate round-trip counterexample remains a real failure. Exhaustive two-byte inputs/size0..2/capacity0..7, explicit/implied modes, longer malformed/overflow/truncated encodings, full capacities, empty/one-byte source-output overlap without positive memcpy overlap, decoder pos/objectIdLen alias, readonly errors and unused/unwritten inputs.'});print((out/'run.log').read_text())
