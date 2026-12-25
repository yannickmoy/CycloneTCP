"""Exercise actual IPv4 classifiers with numeric oracles and full object frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'ipv4-classification-contexts.json').open()):
 fn=item['fn'];work=out/fn;work.mkdir();profile=run/item['file'].replace('/','__');native=profile/'native-command.txt';control=work/'control.c'
 prefix='#include "'+item['file']+'"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\n'
 if item['kind']=='tentative':body=r'''_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned state profile");
int main(void) {
 NetInterface interface,before;unsigned calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++)for(unsigned mode=0;mode<4;mode++) {
  memset(&interface,low%256,sizeof interface);
  Ipv4AddrState state=part==0?low:part==1?(low<<16):UINT32_MAX-low;
  uint32_t key=low*0x00010001U;
  interface.ipv4Context.addrList[0].state=mode<2?state:IPV4_ADDR_STATE_TENTATIVE;
  interface.ipv4Context.addrList[0].addr=key^(mode%2);
  memcpy(&before,&interface,sizeof interface);unsigned matches=0;
  for(unsigned k=IPV4_ADDR_LIST_SIZE;k>0;k--)matches+=(before.ipv4Context.addrList[k-1].state==IPV4_ADDR_STATE_TENTATIVE && before.ipv4Context.addrList[k-1].addr==key);
  bool_t result=ipv4IsTentativeAddr(&interface,key);calls++;assert(result==(matches?TRUE:FALSE));assert(memcmp(&interface,&before,sizeof interface)==0);
 }
 assert(calls==786432);printf("actual_calls=%u; full interface frames and state/key oracle passed\n",calls);
}
'''
 else:body=r'''static unsigned oracle(unsigned a,unsigned b,unsigned c,unsigned d) {
 if(a==127)return 1;
 if((a==255 && b==255 && c==255 && d==255) || (a==224 && b==0 && c==0) || (a==169 && b==254))return 2;
 return 3;
}
int main(void) {
 unsigned calls=0;
 for(unsigned pair=0;pair<65536;pair++)for(unsigned edge=0;edge<8;edge++)for(unsigned mode=0;mode<2;mode++) {
  static const unsigned tails[]={0,1,255,256,257,32768,65534,65535};
  unsigned a=mode?tails[edge]/256:pair/256,b=mode?tails[edge]%256:pair%256,c=mode?pair/256:tails[edge]/256,d=mode?pair%256:tails[edge]%256;
  uint32_t address=IPV4_ADDR(a,b,c,d);unsigned result=ipv4GetAddrScope(address);calls++;assert(result==oracle(a,b,c,d));
 }
 assert(calls==1048576);printf("actual_calls=%u; independent octet classification oracle passed\n",calls);
}
'''
 control.write_text(prefix+body);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-classification-contexts.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True};results.append(result);v.write_json(work/'result.json',result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'targets':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual default-capacity C bodies. Tentative: three uint32 state partitions, equal/unequal keys, forced tentative controls and complete interface frames. Scope: each 16-bit pair combined with eight boundary pairs in both positions, independent octet oracle. ASan/UBSan. Native controls are bounded; partial initialization is checked separately by formal callers.'})
