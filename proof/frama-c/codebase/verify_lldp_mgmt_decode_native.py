"""Check actual decoder with a byte arithmetic oracle, optional outputs and legal byte views."""
import argparse,pathlib,json,shlex,sys
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_tlv.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp_tlv.c"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
_Static_assert(sizeof(LldpMgmtAddrTlv1)==2 && sizeof(LldpMgmtAddrTlv2)==6 && offsetof(LldpMgmtAddrTlv2,oidLen)==5 && sizeof(size_t)==8,"Reviewed layout");
static unsigned long calls;
static error_t reference(const uint8_t *v,size_t n,size_t *offset){
 if(n<2)return ERROR_INVALID_SYNTAX;
 unsigned a=v[0];if(a<1 || a>31)return ERROR_INVALID_SYNTAX;
 if(n<a+7U)return ERROR_INVALID_SYNTAX;
 unsigned oid=v[a+6];if(oid>128 || n<a+7U+oid)return ERROR_INVALID_SYNTAX;
 *offset=a+1;return NO_ERROR;
}
static void check(unsigned a,unsigned oid,size_t length,unsigned mask){
 uint8_t buffer[544],old[544];memset(buffer,0xa7,sizeof buffer);unsigned offset=(a+oid)%3;uint8_t *v=buffer+offset;v[0]=a;if(a>=1 && a<=31)v[a+6]=oid;memcpy(old,buffer,sizeof buffer);
 struct Outputs{uint64_t left;const LldpMgmtAddrTlv1 *one;const LldpMgmtAddrTlv2 *two;uint64_t right;} actual,want;
 memset(&actual,0xa7,sizeof actual);actual.one=(LldpMgmtAddrTlv1 *)(v+100);actual.two=(LldpMgmtAddrTlv2 *)(v+200);memcpy(&want,&actual,sizeof actual);size_t pos=0;error_t expected=reference(v,length,&pos);
 if(expected==NO_ERROR){if(mask&1)want.one=(LldpMgmtAddrTlv1 *)v;if(mask&2)want.two=(LldpMgmtAddrTlv2 *)(v+pos);}
 error_t got=lldpDecodeMgmtAddrTlv(v,length,(mask&1)?&actual.one:NULL,(mask&2)?&actual.two:NULL);calls++;
 assert(got==expected && memcmp(&actual,&want,sizeof actual)==0 && memcmp(buffer,old,sizeof buffer)==0);
}
int main(void){
 for(unsigned a=0;a<256;a++)for(unsigned oid=0;oid<256;oid++){
  const size_t lengths[]={0,1,2,7,a+6,a+7,a+6+oid,a+7+oid,a+8+oid,SIZE_MAX};
  for(unsigned k=0;k<10;k++)for(unsigned mask=0;mask<4;mask++)check(a,oid,lengths[k],mask);
 }
 for(unsigned a=1;a<=31;a++)for(unsigned oid=0;oid<=128;oid++){
  size_t prefix=a+7;uint8_t *value=malloc(prefix);assert(value);value[0]=a;value[a+6]=oid;
  const LldpMgmtAddrTlv1 *one;const LldpMgmtAddrTlv2 *two;
  assert(lldpDecodeMgmtAddrTlv(value,SIZE_MAX,&one,&two)==NO_ERROR && one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1));calls++;free(value);
 }
 for(unsigned a=0;a<256;a++)if(a<1 || a>31){
  uint8_t *value=malloc(1);assert(value);*value=a;
  assert(lldpDecodeMgmtAddrTlv(value,SIZE_MAX,NULL,NULL)==ERROR_INVALID_SYNTAX);calls++;free(value);
 }
 for(unsigned n=0;n<2;n++){assert(lldpDecodeMgmtAddrTlv(NULL,n,NULL,NULL)==ERROR_INVALID_SYNTAX);calls++;}
 const LldpMgmtAddrTlv1 * const readonly_one=NULL;const LldpMgmtAddrTlv2 * const readonly_two=NULL;
 assert(lldpDecodeMgmtAddrTlv(NULL,1,(const LldpMgmtAddrTlv1 **)&readonly_one,(const LldpMgmtAddrTlv2 **)&readonly_two)==ERROR_INVALID_SYNTAX && readonly_one==NULL && readonly_two==NULL);calls++;
 uint8_t value[8];value[0]=1;value[7]=129;
 assert(lldpDecodeMgmtAddrTlv(value,SIZE_MAX,(const LldpMgmtAddrTlv1 **)&readonly_one,(const LldpMgmtAddrTlv2 **)&readonly_two)==ERROR_INVALID_SYNTAX);calls++;
 /* Character view of an actual pointer object: input may overlap an output. */
 struct Alias{const LldpMgmtAddrTlv1 *one;uint8_t tail[32];} alias;
 uint8_t *bytes=(uint8_t *)&alias;memset(&alias,0,sizeof alias);bytes[0]=1;bytes[7]=0;
 assert(lldpDecodeMgmtAddrTlv(bytes,8,&alias.one,NULL)==NO_ERROR && alias.one==(LldpMgmtAddrTlv1 *)bytes);calls++;
 /* Both explicitly named union pointer members are written; last member is active. */
 union PointerOutputs{const LldpMgmtAddrTlv1 *one;const LldpMgmtAddrTlv2 *two;} overlap;
 value[0]=1;value[7]=0;
 assert(lldpDecodeMgmtAddrTlv(value,8,&overlap.one,&overlap.two)==NO_ERROR && overlap.two==(LldpMgmtAddrTlv2 *)(value+2));calls++;
 printf("actual_calls=%lu; exhaustive two length octets,10 lengths includingSIZE_MAX,four output masks,3999 exact-prefix allocations with unwritten intervening bytes and no OID payload,225 one-byte malformed allocations,readonly errors,input-output alias,union output alias\n",calls);
 assert(calls==2625670UL);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
assert 'actual_calls=2625670;' in (out/'run.log').read_text();v.write_json(out/'result.json',{'actual_calls':2625670,'inputs_unchanged':True,'scope':'Actual body, separate arithmetic oracle, full byte domains, ten length choices and four output masks, exact read-prefix allocations with advertisedSIZE_MAX; input-output byte alias and union last-output-wins. No promise of readable OID payload; actual decoder never reads it. Sanitizers do not establish initialization; Eva checked separately.'});print((out/'run.log').read_text(),flush=True)
