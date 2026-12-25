"""Exercise actual LLDP extraction with an arithmetic oracle and field/frame checks."""
import argparse,pathlib,json,shlex,sys,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_tlv.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp_tlv.c"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
_Static_assert(sizeof(LldpTlvHeader)==2 && sizeof(size_t)==8 && LLDP_MAX_LLDPDU_SIZE>=100,"Reviewed layout");
static unsigned long calls;
static error_t reference(const LldpDataUnit *du,size_t pos,LldpTlv *tlv,size_t *next){
 tlv->pos=pos;tlv->type=0;tlv->length=0;tlv->value=NULL;*next=pos;
 if(pos>=du->length)return ERROR_END_OF_STREAM;
 if(du->length-pos<2)return ERROR_INVALID_SYNTAX;
 size_t n=256*(du->data[pos]%2)+du->data[pos+1];
 if(n>du->length-pos-2)return ERROR_INVALID_SYNTAX;
 unsigned type=du->data[pos]/2;if(!type)return ERROR_END_OF_STREAM;
 tlv->type=type;tlv->length=n;tlv->value=(uint8_t *)du->data+pos+2;*next=pos+2+n;return NO_ERROR;
}
static void check(unsigned pair,size_t pos,size_t length,int first){
 LldpDataUnit du,old;memset(&du,0xa7,sizeof du);if(length>LLDP_MAX_LLDPDU_SIZE)length=LLDP_MAX_LLDPDU_SIZE;du.length=length;du.pos=pos;
 size_t start=first?0:pos;if(start+1<sizeof du.data){du.data[start]=pair/256;du.data[start+1]=pair%256;}
 memcpy(&old,&du,sizeof du);struct Output{uint64_t left;LldpTlv tlv;uint64_t right;} actual,want;
 memset(&actual,0xa7,sizeof actual);memcpy(&want,&actual,sizeof actual);size_t next;
 error_t expected=reference(&du,start,&want.tlv,&next);error_t got=first?lldpGetFirstTlv(&du,&actual.tlv):lldpGetNextTlv(&du,&actual.tlv);calls++;
 old.pos=next;assert(got==expected && memcmp(&du,&old,sizeof du)==0 && memcmp(&actual,&want,sizeof actual)==0);
}
int main(void){
 const size_t offsets[]={0,1,7};
 for(unsigned pair=0;pair<65536;pair++){
  size_t n=256*((pair/256)%2)+pair%256;
  for(unsigned k=0;k<3;k++){
   size_t pos=offsets[k];size_t lengths[]={0,pos,pos+1,pos+2,pos+2+n,pos+1+n,pos+3+n,sizeof(((LldpDataUnit*)0)->data)};
   for(unsigned j=0;j<8;j++)check(pair,pos,lengths[j],0);
  }
  size_t lengths[]={0,1,2,2+n,1+n,3+n,sizeof(((LldpDataUnit*)0)->data)};
  for(unsigned j=0;j<7;j++)check(pair,SIZE_MAX,lengths[j],1);
 }
 const size_t cursors[]={SIZE_MAX,SIZE_MAX-1,LLDP_MAX_LLDPDU_SIZE+1};
 for(unsigned k=0;k<3;k++){
  const LldpDataUnit du={.length=0,.pos=cursors[k]};LldpTlv tlv;
  assert(lldpGetNextTlv((LldpDataUnit *)&du,&tlv)==ERROR_END_OF_STREAM && tlv.pos==cursors[k] && tlv.type==0 && tlv.length==0 && tlv.value==NULL);calls++;
 }
 const LldpDataUnit errors[3]={{.length=1,.pos=0},{.data={2,1},.length=2,.pos=0},{.data={0,1},.length=3,.pos=0}};
 const error_t expected[]={ERROR_INVALID_SYNTAX,ERROR_INVALID_SYNTAX,ERROR_END_OF_STREAM};
 for(unsigned k=0;k<3;k++){LldpTlv tlv;assert(lldpGetNextTlv((LldpDataUnit *)&errors[k],&tlv)==expected[k] && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==NULL);calls++;}
 LldpDataUnit fresh;fresh.length=3;fresh.data[0]=2;fresh.data[1]=1;LldpTlv tlv;
 assert(lldpGetFirstTlv(&fresh,&tlv)==NO_ERROR && fresh.pos==3 && tlv.length==1 && tlv.type==1 && tlv.value==fresh.data+2);calls++;
 fresh.pos=LLDP_MAX_LLDPDU_SIZE-2;fresh.length=LLDP_MAX_LLDPDU_SIZE;fresh.data[fresh.pos]=254;fresh.data[fresh.pos+1]=0;
 assert(lldpGetNextTlv(&fresh,&tlv)==NO_ERROR && fresh.pos==LLDP_MAX_LLDPDU_SIZE && tlv.value==fresh.data+LLDP_MAX_LLDPDU_SIZE && tlv.length==0 && tlv.type==127);calls++;
 printf("actual_calls=%lu; exhaustive 65536 headers, offsets0/1/7, truncation/exact/extra/max lengths, first arbitrary old cursor, readonly errors, uninitialized payload, one-past zero payload\n",calls);
 assert(calls==2031624UL);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
assert 'actual_calls=2031624;' in (out/'run.log').read_text();v.write_json(out/'result.json',{'actual_calls':2031624,'inputs_unchanged':True,'scope':'Actual two functions, arithmetic byte oracle; padding frame checked natively but only named-field initialization specified. Existing PDU/output separation retained. ASan/UBSan do not detect uninitialized reads; Eva checks those separately.'});print((out/'run.log').read_text(),flush=True)
