"""Exercise the actual DNS-SD reset loops with full object frame checks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dns_sd__dns_sd_responder.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "dns_sd/dns_sd_responder.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(DNS_SD_RESPONDER_SUPPORT==ENABLED && sizeof(MdnsState)==4 && (MdnsState)-1>0,"Reviewed enabled unsigned state profile");
int main(void) {
 DnsSdResponderContext context,before;DnsSdResponderService services[8],expected[8];unsigned calls=0;
 for(unsigned mode=0;mode<2;mode++)for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++)for(unsigned count=0;count<=8;count++) {
  uint32_t value=part==0?low:part==1?(low<<16):UINT32_MAX-low;
  memset(&context,low%256,sizeof context);memset(services,(low+1)%256,sizeof services);
  context.numServices=count;context.services=services;
  for(unsigned k=0;k<8;k++)services[k].state=value;
  memcpy(&before,&context,sizeof context);memcpy(expected,services,sizeof services);
  for(unsigned k=0;k<count;k++)expected[k].state=MDNS_STATE_INIT;
  if(mode==0){assert(dnsSdResponderStartProbing(&context)==NO_ERROR);assert(dnsSdResponderStartProbing(NULL)==ERROR_INVALID_PARAMETER);}
  else{dnsSdResponderLinkChangeEvent(&context);dnsSdResponderLinkChangeEvent(NULL);}
  calls+=2;assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(services,expected,sizeof services)==0);
 }
 for(unsigned mode=0;mode<2;mode++)for(unsigned which=0;which<2;which++) {
  memset(&context,0x55,sizeof context);context.numServices=0;context.services=which?services+8:NULL;memcpy(&before,&context,sizeof context);
  if(mode==0)assert(dnsSdResponderStartProbing(&context)==NO_ERROR);else dnsSdResponderLinkChangeEvent(&context);
  calls++;assert(memcmp(&context,&before,sizeof context)==0);
 }
 assert(calls==7077892);printf("actual_calls=%u; full context and service frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'Two actual enabled service reset loops. Three 65536-value uint32 state partitions, all counts zero through eight, paired NULL calls, empty NULL/one-past tables. Complete context and service object frames checked.'});print(text)
