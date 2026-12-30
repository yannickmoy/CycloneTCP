"""Check actual negotiation-record flags, post-store byte parsing and frames with ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nts__nts_client_misc.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'nts-negotiation-records-contexts.json').open())
source=r'''
#include "nts/nts_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NTS_CLIENT_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed negotiation parser profile");
'''
for it in items:
 fn,f,ident,err=it['fn'],it['field'],it['id'],it['error'];s=r'''
_Static_assert(IDENT==EXPECTED,"Reviewed wire identifier");
static const NtsClientContext readonly_FUNCTION={.FIELD=-1};
static unsigned test_FUNCTION(void) {
 NtsClientContext context,expected;uint8_t input[10],saved[10];unsigned calls=0;
 for(unsigned pair=0;pair<65536;pair++)for(unsigned mode=0;mode<14;mode++){
  memset(&context,pair%256,sizeof context);memset(input,(pair+1)%256,sizeof input);context.FIELD=0;
  ptrdiff_t displacement=(ptrdiff_t)((mode-8)%3)-1;
  uint8_t *body=mode<8?input+mode:((uint8_t *)&context)+offsetof(NtsClientContext,FIELD)+displacement;
  body[0]=pair/256;body[1]=pair%256;
  if(mode>=11)context.FIELD=0;
  memcpy(&expected,&context,sizeof context);memcpy(saved,input,sizeof input);error_t result;
  if(expected.FIELD!=0)result=ERROR_INVALID_SYNTAX;
  else {
   expected.FIELD=TRUE;
   const uint8_t *after=mode<8?input+mode:((const uint8_t *)&expected)+offsetof(NtsClientContext,FIELD)+displacement;
   result=((unsigned)after[0]*256+after[1]==EXPECTED)?NO_ERROR:ERROR_CODE;
  }
  assert(FUNCTION(&context,body,2)==result);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(input,saved,sizeof input)==0);
  assert(FUNCTION(&context,NULL,2)==ERROR_INVALID_SYNTAX);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 const size_t high[3]={0,UINT64_C(1)<<32,SIZE_MAX-UINT16_MAX};
 for(unsigned p=0;p<3;p++)for(unsigned low=0;low<65536;low++){
  size_t length=high[p]+low;if(length==2)continue;
  memset(&context,low%256,sizeof context);context.FIELD=0;memcpy(&expected,&context,sizeof context);expected.FIELD=TRUE;
  assert(FUNCTION(&context,NULL,length)==ERROR_CODE);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 const uint32_t prefixes[3]={0,UINT32_C(0x80000000),UINT32_C(0xffff0000)};
 for(unsigned p=0;p<3;p++)for(unsigned low=0;low<65536;low++){
  int32_t flag=(int32_t)(prefixes[p]+low);if(flag==0)continue;
  memset(&context,low%256,sizeof context);context.FIELD=flag;memcpy(&expected,&context,sizeof context);
  assert(FUNCTION(&context,NULL,2)==ERROR_INVALID_SYNTAX);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(FUNCTION((NtsClientContext *)&readonly_FUNCTION,NULL,2)==ERROR_INVALID_SYNTAX);calls++;
 context.FIELD=0;memcpy(&expected,&context,sizeof context);expected.FIELD=TRUE;
 assert(FUNCTION(&context,input+10,SIZE_MAX)==ERROR_CODE);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
 static const uint8_t wanted[2]={EXPECTED/256,EXPECTED%256};context.FIELD=0;memcpy(&expected,&context,sizeof context);expected.FIELD=TRUE;
 assert(FUNCTION(&context,wanted,2)==NO_ERROR);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
 assert(calls==2228225);return calls;
}
'''.replace('FUNCTION',fn).replace('FIELD',f).replace('ERROR_CODE',err).replace('IDENT',ident).replace('EXPECTED',str(it['value']));source+=s
source+='int main(void){unsigned calls=0;\n'+''.join(' calls+=test_'+x['fn']+'();\n' for x in items)+r''' assert(calls==4456450);printf("actual_calls=%u; full identifier domain, post-store aliases, repeated records, full-width flag/length partitions, readonly inputs and complete frames passed\n",calls);
}
''';control.write_text(source)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nts-negotiation-records-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'per_function':2228225,'scope':'For each parser, all 65536 candidate identifiers at eight separate input offsets and three flag-relative overlaps, with both natural overlap-produced flags and forced-zero flags, then a repeated NULL-body record. Three size_t partitions of wrong lengths; three signed-flag bit partitions of nonzero duplicates. Actual read-only duplicate context and valid body, one-past error input. Oracle updates a separate expected flag before reading aliased expected bytes and compares the arithmetic identifier. Complete context/input frames, ASan/UBSan. Forced-zero flag cases necessarily overwrite overlapping input bytes before the call; they are not claimed to retain every requested pair as the actual aliased payload.'});print(text)
