"""Native read-only NetBIOS comparison checks; default C locale."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();out=a.out.resolve();out.mkdir();profile=run/'netbios__nbns_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "netbios/nbns_common.c"
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NBNS_CLIENT_SUPPORT==ENABLED && NBNS_RESPONDER_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED,"Reviewed active profile");
_Static_assert(sizeof(size_t)==8 && CHAR_MIN==-128,"Reviewed machine profile");
static unsigned long count=0;
static unsigned upper(unsigned x){return x>=97&&x<=122?x-32:x;}
static bool_t reference(const uint8_t *m,size_t length,size_t pos,const char_t *name){
 if(pos+34>=length)return FALSE;
 if(m[pos]!=32)return FALSE;
 unsigned cursor=0;
 for(unsigned k=0;k<16;k++){
  unsigned a=m[pos+1+2*k],b=m[pos+2+2*k];if(a<65||a>80||b<65||b>80)return FALSE;
  if(k<15&&cursor==k){unsigned c=16*(a-65)+(b-65);if(c==32&&(unsigned char)name[cursor]==0){cursor=99;continue;}if((unsigned char)name[cursor]==0||upper(c)!=upper((unsigned char)name[cursor]))return FALSE;cursor++;}
 }
 return m[pos+33]==0?TRUE:FALSE;
}
static void check(uint8_t *m,size_t length,size_t pos,char_t *name,int alias){
 uint8_t saved[64];char_t old[15];memcpy(saved,m,64);if(!alias&&name)memcpy(old,name,15);
 bool_t want=reference(m,length,pos,name);bool_t got=nbnsCompareName((const NbnsHeader *)m,length,pos,name);assert(got==want);assert(memcmp(m,saved,64)==0);if(!alias&&name)assert(memcmp(name,old,15)==0);count++;
}
static void pattern(uint8_t *m,size_t pos,unsigned seed){memset(m,0x71,64);m[pos]=32;for(unsigned k=0;k<16;k++){unsigned byte=(seed+k*7)%256;m[pos+1+2*k]=(uint8_t)(65+byte/16);m[pos+2+2*k]=(uint8_t)(65+byte%16);}m[pos+33]=0;}
int main(void){
 uint8_t message[64];char_t name[15];size_t offsets[]={0,12,30};
 for(unsigned pair=0;pair<65536;pair++)for(unsigned p=0;p<3;p++)for(unsigned mode=0;mode<2;mode++){size_t pos=offsets[p];pattern(message,pos,65);message[pos+1]=(uint8_t)(pair/256);message[pos+2]=(uint8_t)pair;memset(name,mode?0:'a',15);check(message,64,pos,name,0);}
 for(unsigned value=0;value<256;value++)for(unsigned slot=0;slot<15;slot++)for(unsigned ref=0;ref<256;ref++){size_t pos=12;pattern(message,pos,65);for(unsigned k=0;k<15;k++){message[pos+1+2*k]='E';message[pos+2+2*k]='B';name[k]='a';}message[pos+1+2*slot]=(uint8_t)(65+value/16);message[pos+2+2*slot]=(uint8_t)(65+value%16);name[slot]=(char_t)ref;check(message,64,pos,name,0);}
 for(unsigned seed=0;seed<256;seed++)for(unsigned p=0;p<3;p++){size_t pos=offsets[p];pattern(message,pos,seed);for(unsigned start=0;start<50;start++)check(message,64,pos,(char_t *)message+start,1);for(unsigned length=33;length<=35;length++)for(unsigned mode=0;mode<2;mode++){memset(name,mode?0:'a',15);check(message,pos+length,pos,name,0);}}
 assert(nbnsCompareName(NULL,0,0,NULL)==FALSE);count++;
 assert(nbnsCompareName(NULL,0,SIZE_MAX,NULL)==FALSE);count++;
 pattern(message,0,65);message[0]=0;check(message,64,0,NULL,1);
 message[0]=32;message[1]=0;check(message,64,0,NULL,1);
 // Fifteen bytes match even when a longer reference continues beyond them.
 pattern(message,12,65);for(unsigned k=0;k<15;k++){message[13+2*k]='E';message[14+2*k]='B';name[k]='a';}check(message,64,12,name,0);assert(nbnsCompareName((const NbnsHeader *)message,64,12,name)==TRUE);count++;
 // A padding stop only validates later nibble ranges, not space values.
 name[0]=0;message[13]='C';message[14]='A';check(message,64,12,name,0);assert(nbnsCompareName((const NbnsHeader *)message,64,12,name)==TRUE);count++;
 char_t empty_name[1]={0};assert(nbnsCompareName((const NbnsHeader *)message,64,12,empty_name)==TRUE);count++;assert(empty_name[0]==0);
 message[13]='E';message[14]='B';message[15]='C';message[16]='A';char_t short_name[2]={'a',0};assert(nbnsCompareName((const NbnsHeader *)message,64,12,short_name)==TRUE);count++;assert(short_name[0]=='a'&&short_name[1]==0);
 assert(count==1419274UL);printf("actual_calls=%lu; exhaustive first pair and decoded/reference bytes; readonly frames;38400 source/reference aliases; NULL early errors;15-byte and padding semantics\n",count);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(cmd,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'actual_calls':int(m[1]),'scope':'Default C locale; exhaustive first encoded pairs and all decoded/reference byte pairs at every name position,38400 source/reference aliases, boundaries and NULL errors; all15 reference bytes initialized for the matrix, plus one/two-byte NUL-terminated controls; no writes.'};v.write_json(out/'result.json',result);print(text,flush=True)
