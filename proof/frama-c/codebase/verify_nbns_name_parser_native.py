"""Finite parsing, optional-output, alias and outside-contract wrap controls."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();out=a.out.resolve();out.mkdir();profile=run/'netbios__nbns_common.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "netbios/nbns_common.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(NBNS_CLIENT_SUPPORT==ENABLED && NBNS_RESPONDER_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED && sizeof(size_t)==8 && CHAR_MIN==-128 && _Alignof(NbnsHeader)==1 && sizeof(NbnsHeader)==12,"Reviewed profile");
typedef union { NbnsHeader header; unsigned char bytes[112]; } Storage;
static unsigned long count=0;
static size_t reference(unsigned char *bytes,size_t length,size_t pos,char_t *out){
 size_t end=pos+34;if(end>=length)return 0;if(bytes[pos]!=32)return 0;
 unsigned written=0;int padding=0;
 for(unsigned pair=0;pair<16;pair++){
  unsigned h=bytes[pos+1+2*pair],l=bytes[pos+2+2*pair];if(h<65||h>80||l<65||l>80)return 0;
  unsigned value=16*(h-65)+(l-65);
  if(pair<15&&!padding){if(value==32)padding=1;else{if(out)out[written]=(char_t)value;written++;}}
 }
 if(bytes[pos+33]!=0)return 0;if(out)out[written]=0;return end;
}
static void run(Storage *initial,size_t length,size_t pos,int destination){
 Storage actual=*initial,expected=*initial;char_t out[18],want[18];for(unsigned j=0;j<18;j++)out[j]=(char_t)(j*31+17);memcpy(want,out,sizeof out);
 char_t *a=destination==-2?NULL:destination==-1?out+1:(char_t *)actual.bytes+destination;
 char_t *e=destination==-2?NULL:destination==-1?want+1:(char_t *)expected.bytes+destination;
 size_t wr=reference(expected.bytes,length,pos,e);size_t got=nbnsParseName(&actual.header,length,pos,a);count++;assert(got==wr);assert(memcmp(actual.bytes,expected.bytes,sizeof actual.bytes)==0);assert(memcmp(out,want,sizeof out)==0);
 if(got&&a){int found=0;for(unsigned i=0;i<16;i++)if(a[i]==0){found=1;break;}assert(found);}
}
static void encode(Storage *s,size_t pos,unsigned seed){
 for(size_t i=0;i<sizeof s->bytes;i++)s->bytes[i]=(unsigned char)(seed+37*i);
 s->bytes[pos]=32;for(unsigned j=0;j<16;j++){unsigned c=(seed+17*j)%256;s->bytes[pos+1+2*j]=65+c/16;s->bytes[pos+2+2*j]=65+c%16;}s->bytes[pos+33]=0;
}
int main(int argc,char **argv){
 if(argc>1){unsigned char *p=malloc(64);assert(p);memset(p,0,64);size_t pos=SIZE_MAX-15;assert(pos+34==18 && pos+34<64);printf("outside_precondition_wrap: length64, posSIZE_MAX-15, guard admits read\n");fflush(stdout);size_t result=nbnsParseName((const NbnsHeader *)p,64,pos,NULL);free(p);return (int)result;}
 Storage input;size_t offsets[]={0,12,30};
 for(unsigned pair=0;pair<65536;pair++)for(unsigned k=0;k<3;k++)for(int dest=-2;dest<=-1;dest++){
  size_t pos=offsets[k];encode(&input,pos,65);input.bytes[pos+1]=pair/256;input.bytes[pos+2]=pair%256;run(&input,pos+35,pos,dest);
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned k=0;k<3;k++){
  size_t pos=offsets[k];encode(&input,pos,seed);
  for(int dest=-2;dest<=-1;dest++)for(unsigned n=0;n<3;n++)run(&input,pos+33+n,pos,dest);
  for(unsigned change=0;change<34;change++)for(int dest=-2;dest<=-1;dest++){
   Storage modified=input;modified.bytes[pos+change]=(unsigned char)seed;run(&modified,pos+35,pos,dest);
  }
  for(int dest=0;dest<80;dest++)run(&input,pos+35,pos,dest);
 }
 assert(nbnsParseName(NULL,0,0,NULL)==0);count++;
 char_t fresh[16];assert(nbnsParseName(NULL,0,SIZE_MAX,fresh)==0);count++;
 encode(&input,12,0);for(unsigned i=13;i<45;i++)input.bytes[i]='A';assert(nbnsParseName(&input.header,47,12,fresh)==46);count++;for(unsigned i=0;i<16;i++)assert(fresh[i]==0);
 printf("actual_calls=%lu; all first-nibble byte pairs, every mutated encoded byte, offsets, error lengths, optional output, legal overlaps and complete source/output frames passed\n",count);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(cmd,out,'compile');v.command_run([str(out/'control')],out,'run')
 try:v.command_run([str(out/'control'),'--wrap'],out,'outside-precondition-wrap')
 except RuntimeError as e:wrap_error=str(e)
 else:raise AssertionError('Expected native wrap-path memory error did not reproduce')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;negative=(out/'outside-precondition-wrap.log').read_text();assert 'AddressSanitizer' in negative or 'runtime error:' in negative;result={'actual_calls':int(m[1]),'scope':'Every65536 first-nibble pair;256 mutation values at all34 encoded bytes; offsets0,12,30; lengthspos+33..35; NULL/separate output and80 output offsets in same112-byte backing; full byte frames; fresh output.','outside_precondition_wrap':{'reproduced':True,'error':wrap_error,'pos':'SIZE_MAX-15','length':64,'wrapped_end':18,'qualification':'This path violates the explicit no-admitted-wrap condition and readable-input range. It is not counted as a positive valid-input test.'}};v.write_json(out/'result.json',result);print(text,flush=True);print('Outside-precondition wrap path reproduced a sanitizer failure.',flush=True)
