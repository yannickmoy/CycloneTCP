"""Check normal actual callers and the scalar facts behind the 32/64-bit loop-bound defect.

The large table call is not executed. The scalar proof is explicitly a source-linked
boundary model, not an independently checked whole-function nontermination theorem.
"""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_debug.c';src=profile/'coapGetParamName/command.txt';native=profile/'native-command.txt';production=(r/'coap/coap_debug.c').read_text();f=next(x for x in inventory.definitions(production) if x['name']=='coapGetParamName');body=production[f['body_start']:f['end']]
for fragment in ['uint_t i;','for(i = 0; i < paramListLen; i++)','if(paramList[i].value == value)','return paramList[i].name;','return defaultName;']:assert fragment in body,fragment
assert 'size_t paramListLen' in f['signature'];header=(r/'coap/coap_debug.h').read_text();assert re.search(r'uint8_t value;\s*const char_t \*name;',header)
v.write_json(out/'source-link.json',{'function_signature':f['signature'],'index_declaration':'uint_t i;','condition':'i < paramListLen','step':'i++','compared_field':'uint8_t value','claim':'If size_t length exceeds UINT_MAX and input value exceeds UINT8_MAX, every uint_t index passes the loop test and no table byte can match. Unsigned increment wraps, so valid initialized storage permits an infinite loop. Actual large-table execution is not attempted.','scope':'Scalar facts plus reviewed source structure, not a whole-function formal nontermination certificate.'})
h=out/'control.c';h.write_text(r'''
#include "coap/coap_debug.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <string.h>
#include <stdio.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8 && sizeof(((CoapParamName *)0)->value)==1,"Reviewed index/count/value widths");
int main(void) {
 struct Table {const CoapParamName *p;size_t n;} tables[]={
 {coapTypeList,arraysize(coapTypeList)},{coapCodeList,arraysize(coapCodeList)},
 {coapObserveList,arraysize(coapObserveList)},{coapContentFormatList,arraysize(coapContentFormatList)}};
 unsigned calls=0;
 for(unsigned t=0;t<4;t++) for(unsigned test=0;test<259;test++) {
  uint_t value=test==258 ? UINT32_MAX : test;
  const char *expected=NULL;int found=0;
  for(size_t k=tables[t].n;k>0;k--)if(tables[t].p[k-1].value==value){expected=tables[t].p[k-1].name;found=1;}
  const char *actual=coapGetParamName(value,tables[t].p,tables[t].n);
  if(found)assert(actual==expected);else assert(strcmp(actual,"Unknown")==0);calls++;
 }
 char payload[1];CoapParamName entries[3];entries[0].value=7;entries[1].value=7;entries[2].value=9;entries[0].name=payload;entries[2].name=NULL;
 assert(coapGetParamName(7,entries,3)==payload);calls++;
 entries[0].name=payload+1;assert(coapGetParamName(7,entries,3)==payload+1);calls++;
 assert(coapGetParamName(9,entries,3)==NULL);calls++;
 assert(strcmp(coapGetParamName(256,entries,3),"Unknown")==0);calls++;
 assert(strcmp(coapGetParamName(7,NULL,0),"Unknown")==0);calls++;
 assert(strcmp(coapGetParamName(7,entries+3,0),"Unknown")==0);calls++;
 CoapParamName unwritten;assert(strcmp(coapGetParamName(7,&unwritten,0),"Unknown")==0);calls++;
 uint_t index=UINT_MAX;size_t large=(size_t)UINT_MAX+1;assert(large==UINT64_C(4294967296));
 assert(index<large);index++;assert(index==0 && index<large);
 index=UINT_MAX;assert(!(index<(size_t)UINT_MAX));
 for(unsigned byte=0;byte<=UINT8_MAX;byte++)assert((uint8_t)byte!=256U);
 assert(calls==1043);
 printf("actual_calls=%u list_sizes=%zu,%zu,%zu,%zu long_count=%zu wrapped_index=0; byte-domain and stopping-bound controls passed\n",calls,tables[0].n,tables[1].n,tables[2].n,tables[3].n,large);
}
''')
model=out/'boundary.c';model.write_text(r'''
#include "core/net.h"
#include "coap/coap_client.h"
#include "coap/coap_debug.h"
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8 && sizeof(((CoapParamName *)0)->value)==1,"Reviewed index/count/value widths");
/*@ requires length > (uint_t)-1;
    terminates \true; exits \false;
    assigns \result \from indirect:index, indirect:length;
    ensures \result == TRUE;
*/
bool_t proofNameLookupGuard(uint_t index,size_t length) {return index < length;}
/*@ requires value > (uint8_t)-1;
    terminates \true; exits \false;
    assigns \result \from indirect:stored, indirect:value;
    ensures \result == FALSE;
*/
bool_t proofNameLookupCannotMatch(uint8_t stored,uint_t value) {return stored == value;}
/*@ terminates \true; exits \false;
    assigns \result \from index;
    ensures \result == (index == (uint_t)-1 ? 0 : index+1);
*/
uint_t proofNameLookupStep(uint_t index) {return index+1;}
''')
extra={src,native,run/'why3.conf',profile/'config/net_config.h',h,model,pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'native-compile');v.command_run([str(out/'control')],out,'native-run')
a=shlex.split(src.read_text());a[a.index('coap/coap_debug.c')]=str(model);names=['proofNameLookupGuard','proofNameLookupCannotMatch','proofNameLookupStep']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');v.command_run(a,out);g=json.load((out/'report.json').open());after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'scalar_model_goals':g,'actual_bounded_calls':1043,'large_table_call_executed':False,'scope':'Universal scalar type/guard/no-match/wrap facts plus finite actual-body callers. No model result is added as an assumption to the production proof; no upper bound is added to the function input contract.'});assert before==after and g and all(x['passed'] for x in g);print((out/'native-run.log').read_text());print('scalar model',len(g),sum(x['passed'] for x in g))
