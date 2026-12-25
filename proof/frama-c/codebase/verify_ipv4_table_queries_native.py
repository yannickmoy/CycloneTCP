"""Exercise actual IPv4 table queries with independent oracles and full object frames."""
import argparse, pathlib, json, sys, shlex, re
r=pathlib.Path.cwd(); b=r/'proof/frama-c/codebase'; sys.path.insert(0,str(b)); import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__); p.add_argument('--run',type=pathlib.Path,required=True); p.add_argument('--out',type=pathlib.Path,required=True); args=p.parse_args(); run=args.run.resolve(); out=args.out.resolve(); out.mkdir(); results=[]
for item in json.load((b/'ipv4-table-queries-contexts.json').open()):
 fn=item['fn']; work=out/fn; work.mkdir(); profile=run/item['file'].replace('/','__'); native=profile/'native-command.txt'; control=work/'control.c'
 prefix='#include "'+item['file']+'"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\n'
 if item['kind']=='host':
  body=r'''_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned state profile");
int main(void) {
 NetInterface interface,before;unsigned calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++) {
  memset(&interface,low%256,sizeof interface);
  interface.ipv4Context.addrList[0].state=part==0?low:part==1?(low<<16):UINT32_MAX-low;
  memcpy(&before,&interface,sizeof interface);unsigned matches=0;
  for(unsigned k=IPV4_ADDR_LIST_SIZE;k>0;k--)matches+=before.ipv4Context.addrList[k-1].state==IPV4_ADDR_STATE_VALID;
  bool_t result=ipv4IsHostAddrValid(&interface);calls++;assert(result==(matches?TRUE:FALSE));assert(memcmp(&interface,&before,sizeof interface)==0);
 }
 assert(calls==196608);printf("actual_calls=%u; full interface frames and state oracle passed\n",calls);
}
'''
 else:
  body=r'''_Static_assert(ARP_CACHE_SIZE==8 && sizeof(ArpState)==4 && (ArpState)-1>0,"Reviewed eight-slot unsigned state profile");
int main(void) {
 NetInterface interface,before;unsigned calls=0;const ArpState active[]={ARP_STATE_INCOMPLETE,ARP_STATE_PERMANENT,UINT32_MAX};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned mask=0;mask<256;mask++)for(unsigned state=0;state<3;state++) {
  memset(&interface,pattern,sizeof interface);uint32_t base=pattern*0x01010101U;
  for(unsigned k=0;k<8;k++){interface.arpCache[k].state=(mask&(1U<<k))?active[state]:ARP_STATE_NONE;interface.arpCache[k].ipAddr=base^(k%3);}
  memcpy(&before,&interface,sizeof interface);
  for(unsigned q=0;q<4;q++) {
   Ipv4Addr key=base^q;ArpCacheEntry *expected=NULL;
   for(unsigned k=8;k>0;k--)if(before.arpCache[k-1].state!=ARP_STATE_NONE && before.arpCache[k-1].ipAddr==key)expected=&interface.arpCache[k-1];
   ArpCacheEntry *result=arpFindEntry(&interface,key);calls++;assert(result==expected);assert(memcmp(&interface,&before,sizeof interface)==0);
  }
 }
 assert(calls==786432);printf("actual_calls=%u; reverse first-match oracle and full interface frames passed\n",calls);
}
'''
 control.write_text(prefix+body)
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-table-queries-contexts.json'}; before=v.inputs(extra); v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after; text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m
 result={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True};results.append(result);v.write_json(work/'result.json',result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'targets':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual default-capacity C bodies. Host: three uint32 state partitions. ARP: every occupancy mask, three active states, 256 key/object patterns, duplicate and absent keys; reverse first-match oracle. Complete interface frames; ASan/UBSan. Native controls are bounded; partial initialization is checked separately by formal callers.'})
