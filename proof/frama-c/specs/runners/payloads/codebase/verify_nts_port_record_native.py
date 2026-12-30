"""Check actual two-octet NTS port parsing, overlap semantics and wrong-length frames under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nts__nts_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "nts/nts_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NTS_CLIENT_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed port parser profile");
static const NtsClientContext readonly_context;
int main(void) {
 NtsClientContext context,expected;uint8_t input[10],saved[10];unsigned calls=0;
 for(unsigned pair=0;pair<65536;pair++)for(unsigned mode=0;mode<11;mode++){
  memset(&context,pair%256,sizeof context);memset(input,(pair+1)%256,sizeof input);
  uint8_t *body=mode<8?input+mode:((uint8_t *)&context)+offsetof(NtsClientContext,ntpServerPort)+(int)mode-9;
  body[0]=pair/256;body[1]=pair%256;
  memcpy(&expected,&context,sizeof context);memcpy(saved,input,sizeof input);
  expected.ntpServerPort=(uint16_t)((unsigned)body[0]*256+body[1]);
  assert(ntsClientParseNtpv4PortRecord(&context,body,2)==NO_ERROR);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(input,saved,sizeof input)==0);
 }
 const size_t high[3]={0,UINT64_C(1)<<32,SIZE_MAX-UINT16_MAX};
 for(unsigned p=0;p<3;p++)for(unsigned low=0;low<65536;low++){
  size_t length=high[p]+low;if(length==2)continue;
  memset(&context,low%256,sizeof context);memcpy(&expected,&context,sizeof context);
  assert(ntsClientParseNtpv4PortRecord(NULL,NULL,length)==ERROR_INVALID_SYNTAX);calls++;
  uint8_t unwritten[2];assert(ntsClientParseNtpv4PortRecord(&context,unwritten,length)==ERROR_INVALID_SYNTAX);calls++;
  assert(ntsClientParseNtpv4PortRecord(&context+1,unwritten+2,length)==ERROR_INVALID_SYNTAX);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(ntsClientParseNtpv4PortRecord((NtsClientContext *)&readonly_context,NULL,SIZE_MAX)==ERROR_INVALID_SYNTAX);calls++;
 static const uint8_t readonly_body[2]={0,123};memcpy(&expected,&context,sizeof context);expected.ntpServerPort=123;
 assert(ntsClientParseNtpv4PortRecord(&context,readonly_body,2)==NO_ERROR);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
 assert(calls==1310719);printf("actual_calls=%u; all 65536 port values at eight source offsets and three destination overlaps, full-width wrong lengths, NULL/unwritten/one-past arguments and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'Every unsigned port value at eight separate input offsets and three partial/full destination overlaps; three size_t high partitions with every uint16 low part excluding length 2, each with NULL/unwritten/one-past argument pairs; actual static-const error context and success input. Arithmetic base-256 oracle, complete context/input byte frames and no input/output separation restriction. ASan/UBSan.'});print(text)
