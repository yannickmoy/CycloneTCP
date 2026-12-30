"""Compare the actual PPP checksum against an independent reflected bit recurrence."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ppp__ppp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "ppp/ppp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned calls;
static uint16_t bitwise(const uint8_t *data,size_t length) {
 uint32_t fcs=65535;
 for(size_t i=0;i<length;i++)for(unsigned bit=0;bit<8;bit++) {
  unsigned low=(fcs ^ (data[i] >> bit)) & 1U;
  fcs=(fcs>>1) ^ (low ? 0x8408U : 0U);
 }
 return (uint16_t)(fcs ^ 65535U);
}
static void check(const uint8_t *data,size_t length) {
 uint8_t old[512];assert(length<=sizeof old);
 if(length)memcpy(old,data,length);
 uint16_t actual=pppCalcFcs(data,length);calls++;
 assert(actual==bitwise(data,length));
 if(length)assert(memcmp(old,data,length)==0);
}
int main(void) {
 uint8_t bytes[32];check(NULL,0);check(bytes+32,0);
 for(unsigned a=0;a<256;a++) {bytes[0]=a;check(bytes,1);for(unsigned b=0;b<256;b++){bytes[1]=b;check(bytes,2);}}
 for(unsigned pattern=0;pattern<256;pattern++) {
  for(unsigned k=0;k<32;k++)bytes[k]=(uint8_t)(pattern+31*k);
  for(unsigned length=0;length<=32;length++)check(bytes,length);
 }
 const uint8_t vector[]={49,50,51,52,53,54,55,56,57};check(vector,9);assert(bitwise(vector,9)==0x906e);
 for(unsigned n=0;n<=sizeof fcsTable;n++)check((const uint8_t *)fcsTable,n);
 for(unsigned k=0;k<256;k++) {
  uint32_t expected=k;
  for(unsigned bit=0;bit<8;bit++)expected=(expected>>1)^((expected&1)?0x8408U:0U);
  assert(fcsTable[k]==expected);
 }
 assert(calls==74756);printf("calls=%u; bitwise oracle, input frames, empty cases, table-byte aliases and all 256 table entries passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'actual_calls':74756,'table_entries_checked':256,'scope':'Finite actual-body tests against an independent reflected polynomial recurrence; includes byte views of the immutable table. This is not a universal proof equating the polynomial and table algorithms.'});assert before==after;print((out/'run.log').read_text())
