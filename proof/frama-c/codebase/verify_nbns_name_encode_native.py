"""Native NetBIOS encoding and overlap controls, default C locale."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'netbios__nbns_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "netbios/nbns_common.c"
#include <assert.h>
#include <stdlib.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NBNS_CLIENT_SUPPORT==ENABLED && NBNS_RESPONDER_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED,"Reviewed active profile");
_Static_assert(sizeof(size_t)==8 && CHAR_MIN==-128,"Reviewed machine profile");
static unsigned long count=0;
static unsigned upper(unsigned x){return x>=97&&x<=122?x-32:x;}
static void pair(uint8_t *d,unsigned k,unsigned c){d[1+2*k]=(uint8_t)(65+c/16);d[2+2*k]=(uint8_t)(65+c%16);}
static void reference(char *s,uint8_t *d){
 d[0]=32;
 if(s[0]=='*'&&s[1]==0){pair(d,0,42);for(unsigned i=1;i<15;i++)pair(d,i,0);}
 else {unsigned i=0;for(;i<15&&s[i];i++)pair(d,i,upper((uint8_t)s[i]));for(;i<15;i++)pair(d,i,32);}
 pair(d,15,0);d[33]=0;
}
static void separate(unsigned length,unsigned seed,unsigned offset){
 char *src=malloc(length+1);assert(src);for(unsigned i=0;i<length;i++)src[i]=(char)(1+(seed+i*17)%255);src[length]=0;
 char *saved=malloc(length+1);assert(saved);memcpy(saved,src,length+1);
 uint8_t out[40],want[40];memset(out,0xa7,sizeof out);memcpy(want,out,sizeof out);reference(saved,want+offset);assert(nbnsEncodeName(src,out+offset)==34);assert(memcmp(out,want,sizeof out)==0);assert(memcmp(src,saved,length+1)==0);free(saved);free(src);count++;
}
static void overlap(unsigned length,unsigned seed,unsigned source,unsigned dest){
 uint8_t arena[96],want[96];memset(arena,0xc3,sizeof arena);for(unsigned k=0;k<length;k++)arena[source+k]=(uint8_t)(1+(seed+k*17)%255);arena[source+length]=0;memcpy(want,arena,sizeof arena);
 reference((char *)want+source,want+dest);assert(nbnsEncodeName((char *)arena+source,arena+dest)==34);assert(memcmp(arena,want,sizeof arena)==0);count++;
}
int main(void){
 for(unsigned seed=0;seed<256;seed++)for(unsigned length=0;length<=64;length++)for(unsigned offset=0;offset<=6;offset+=3)separate(length,seed,offset);
 unsigned lengths[]={15,16,31};
 for(unsigned seed=0;seed<256;seed++)for(unsigned source=0;source<=32;source++)for(unsigned dest=0;dest<=32;dest++)for(unsigned k=0;k<3;k++)if(dest!=source+lengths[k])overlap(lengths[k],seed,source,dest);
 // Each nonzero byte at every source position, in exact-sized short strings.
 for(unsigned length=1;length<=15;length++)for(unsigned slot=0;slot<length;slot++)for(unsigned byte=1;byte<=255;byte++){
  char *src=malloc(length+1);assert(src);memset(src,'x',length);src[slot]=(char)byte;src[length]=0;uint8_t out[35],want[35];memset(out,0x77,35);memcpy(want,out,35);reference(src,want);assert(nbnsEncodeName(src,out)==34);assert(memcmp(out,want,35)==0);free(src);count++;
 }
 uint8_t fresh[34];assert(nbnsEncodeName("*",fresh)==34);assert(fresh[0]==32&&fresh[1]=='C'&&fresh[2]=='K'&&fresh[33]==0);for(unsigned k=3;k<=32;k++)assert(fresh[k]=='A');count++;
 assert(nbnsEncodeName("",fresh)==34);for(unsigned k=0;k<15;k++){assert(fresh[1+2*k]=='C');assert(fresh[2+2*k]=='A');}count++;
 printf("actual_calls=%lu; exact-sized inputs; all byte positions; long source/output overlaps; complete arena/output frames; wildcard and empty names\n",count);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(cmd,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;expected=256*65*3+256*(33*33*3-18-17-2)+120*255+2;assert int(m[1])==expected;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'scope':'Default C locale; exact allocations lengths0..64 at three offsets; all255 nonzero bytes at every position through15; source/destination offsets0..32 at lengths15,16,31, excluding dest on original terminator; full byte frames and fresh wildcard/empty outputs. Independent division-based nibble oracle preserves sequential alias effects.'});print(text,flush=True)
