"""Check actual MIB encoders with arithmetic base128 digits and whole-object byte frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mibs__mib_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer profile");
typedef struct {uint8_t oid[48],data[12];size_t pos;} State;
static unsigned long count[2];
static uint8_t *input(State *s,unsigned layout){return layout==0?s->data:layout<4?s->oid+4*(layout-1):(uint8_t *)&s->pos;}
static error_t number(State *s,uint8_t *output,size_t cap,uint32_t value){
 size_t n=1;uint64_t power=1;while(value/power>=128){power*=128;n++;}
 if(s->pos+n>cap)return ERROR_BUFFER_OVERFLOW;
 for(size_t j=0;j<n;j++){unsigned digit=(unsigned)(value/power)%128;output[s->pos+j]=(uint8_t)(digit+(j+1<n?128:0));power/=128;}
 s->pos+=n;return NO_ERROR;
}
static error_t reference(State *s,size_t cap,size_t length,int implied,unsigned layout,int string,int cursor_output){
 uint8_t *source=input(s,layout),*output=cursor_output?(uint8_t *)&s->pos:s->oid;
 if(string){length=0;while(source[length])length++;}
 error_t e;if(!implied){e=number(s,output,cap,(uint32_t)length);if(e)return e;}
 for(size_t k=0;k<length;k++){uint32_t byte=source[k];e=number(s,output,cap,byte);if(e)return e;}
 return NO_ERROR;
}
static void check(State *s,size_t cap,size_t length,int implied,unsigned layout,int string,int cursor_output){
 State expected;memcpy(&expected,s,sizeof expected);error_t want=reference(&expected,cap,length,implied,layout,string,cursor_output);
 uint8_t *source=input(s,layout),*output=cursor_output?(uint8_t *)&s->pos:s->oid;
 error_t got=string?mibEncodeString(output,cap,&s->pos,(char_t *)source,implied):mibEncodeOctetString(output,cap,&s->pos,source,length,implied);
 assert(got==want);assert(memcmp(s,&expected,sizeof expected)==0);count[string]++;
}
int main(void){
 State s;int modes[]={0,1,-1};
 for(unsigned word=0;word<65536;word++)for(size_t n=0;n<=2;n++)for(size_t cap=0;cap<8;cap++)for(unsigned m=0;m<3;m++)for(int string=0;string<2;string++){
  memset(&s,word%256,sizeof s);s.data[0]=(uint8_t)(word/256);s.data[1]=(uint8_t)word;s.data[n]=0;s.pos=0;check(&s,cap,n,modes[m],0,string,0);
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned layout=0;layout<5;layout++)for(unsigned m=0;m<3;m++)for(int string=0;string<2;string++)for(unsigned cp=0;cp<6;cp++)for(unsigned pp=0;pp<3;pp++){
  memset(&s,seed,sizeof s);s.pos=(size_t[]){0,1,7}[pp];uint8_t *source=input(&s,layout);if(layout<4){source[0]=(uint8_t)seed;source[1]=(uint8_t)(255-seed);source[2]=0;}
  size_t cap=(size_t[]){0,1,3,7,48,SIZE_MAX}[cp];check(&s,cap,2,modes[m],layout,string,0);
 }
 // Safe one-byte writes through the cursor's representation. This is outside the helper's separation contract.
 for(unsigned value=0;value<128;value++)for(int string=0;string<2;string++){
  memset(&s,173,sizeof s);s.pos=0;s.data[0]=(uint8_t)value;s.data[1]=0;check(&s,1,1,1,0,string,1);
 }
 for(unsigned k=0;k<3;k++){
  size_t lengths[]={((size_t)UINT32_MAX)+1,UINT64_C(0x1234567887654321),SIZE_MAX};static const size_t readonly=0;
  assert(mibEncodeOctetString(NULL,0,(size_t *)&readonly,NULL,lengths[k],0)==ERROR_BUFFER_OVERFLOW);count[0]++;
 }
 assert(mibEncodeOctetString(NULL,SIZE_MAX,NULL,NULL,0,-1)==NO_ERROR);count[0]++;
 static const char_t empty[]="";assert(mibEncodeString(NULL,SIZE_MAX,NULL,empty,-1)==NO_ERROR);count[1]++;
 static const size_t readonly=0;static const char_t nonempty[]={65,0};assert(mibEncodeString(NULL,0,(size_t *)&readonly,nonempty,0)==ERROR_BUFFER_OVERFLOW);count[1]++;
 uint8_t fresh[3],source[]={65};size_t pos=0;assert(mibEncodeOctetString(fresh,2,&pos,source,1,0)==NO_ERROR && pos==2 && fresh[0]==1 && fresh[1]==65);count[0]++;
 pos=0;assert(mibEncodeString(fresh,2,&pos,nonempty,0)==NO_ERROR && pos==2 && fresh[0]==1 && fresh[1]==65);count[1]++;
 printf("octet_calls=%lu string_calls=%lu total=%lu\n",count[0],count[1],count[0]+count[1]);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
m=re.search(r'octet_calls=(\d+) string_calls=(\d+) total=(\d+)',(out/'run.log').read_text());assert m;v.write_json(out/'result.json',{'octet_calls':int(m[1]),'string_calls':int(m[2]),'actual_calls':int(m[3]),'inputs_unchanged':True,'scope':'Actual MIB/OID bodies and native strlen. Arithmetic power/division oracle and whole-object byte frames; exhaustive byte pairs/length0..2/capacity0..7, explicit/implied modes, in-place/offset source and cursor-representation source, full capacities, readonly prefix-error, NULL implied-empty storage, fresh output and safe one-byte output/cursor alias diagnostics outside the existing helper separation contract.'});print((out/'run.log').read_text())
