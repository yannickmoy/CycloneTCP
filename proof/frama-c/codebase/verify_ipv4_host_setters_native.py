"""ASan/UBSan actual host setters and no-RTOS locks, with byte-based address classification."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--capacity',type=int,default=1);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'ipv4-host-setters-contexts.json').open()):
 fn=t['fn'];ex=t['extended'];d=out/fn;d.mkdir();profile=run/'ipv4__ipv4.c';native=profile/'native-command.txt';control=d/'control.c';index_count=args.capacity+2 if ex else 1;expected=2*65536*index_count*2+7*index_count*2+(5 if ex else 4)
 source=r'''#include "ipv4/ipv4.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(uint_t)==4 && IPV4_ADDR_LIST_SIZE==CAPACITY,"Reviewed capacity and integer layout");
_Static_assert(MDNS_RESPONDER_SUPPORT==DISABLED,"mDNS responder excluded from this profile");
#ifndef _OS_PORT_NONE_H
#error Actual no-RTOS backend required
#endif
static unsigned long calls;
static NetContext core,old_core;
static NetInterface actual,want;
static const NetContext readonly_core={0};
static const NetInterface readonly_iface={0};
static error_t invoke(NetInterface *p,uint_t index,Ipv4Addr addr){return FUNCTION(p,INDEX_ARGUMENT addr);}
static void check(uint_t index,Ipv4Addr addr,int null_input){
 memset(&actual,0xa7,sizeof actual);actual.netContext=&core;memcpy(&want,&actual,sizeof actual);uint8_t octets[4];memcpy(octets,&addr,4);error_t expected;
 if(null_input)expected=ERROR_INVALID_PARAMETER;
 else if(EXTENDED && index>=IPV4_ADDR_LIST_SIZE)expected=ERROR_OUT_OF_RANGE;
 else if(octets[0]>=224 && octets[0]<=239)expected=ERROR_INVALID_ADDRESS;
 else{expected=NO_ERROR;unsigned k=EXTENDED?index:0;want.ipv4Context.addrList[k].addr=addr;want.ipv4Context.addrList[k].conflict=FALSE;want.ipv4Context.addrList[k].state=addr?IPV4_ADDR_STATE_VALID:IPV4_ADDR_STATE_INVALID;}
 error_t got=invoke(null_input?NULL:&actual,index,addr);calls++;
 assert(got==expected && memcmp(&actual,&want,sizeof actual)==0 && memcmp(&core,&old_core,sizeof core)==0);
}
int main(void){
 memset(&core,0x39,sizeof core);memcpy(&old_core,&core,sizeof core);
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned pattern=0;pattern<2;pattern++)for(unsigned slot=0;slot<INDEX_COUNT;slot++)for(unsigned null_input=0;null_input<2;null_input++){
  uint_t index=slot==IPV4_ADDR_LIST_SIZE+1?UINT_MAX:slot;Ipv4Addr addr=pattern?(bits|UINT32_C(0x12340000)):bits*UINT32_C(65537);check(index,addr,null_input);
 }
 const Ipv4Addr edges[]={0,IPV4_BROADCAST_ADDR,IPV4_ADDR(223,255,255,255),IPV4_ADDR(224,0,0,0),IPV4_ADDR(239,255,255,255),IPV4_ADDR(240,0,0,0),IPV4_ADDR(127,0,0,1)};
 for(unsigned e=0;e<7;e++)for(unsigned slot=0;slot<INDEX_COUNT;slot++)for(unsigned null_input=0;null_input<2;null_input++){uint_t index=slot==IPV4_ADDR_LIST_SIZE+1?UINT_MAX:slot;check(index,edges[e],null_input);}
 assert(invoke((NetInterface *)&readonly_iface,0,IPV4_ADDR(224,0,0,1))==ERROR_INVALID_ADDRESS);calls++;
 BAD_INDEX_CONTROL
 NetInterface iface;iface.netContext=(NetContext *)&readonly_core;assert(invoke(&iface,0,0)==NO_ERROR && iface.ipv4Context.addrList[0].addr==0 && iface.ipv4Context.addrList[0].state==IPV4_ADDR_STATE_INVALID && iface.ipv4Context.addrList[0].conflict==FALSE);calls++;
 NetInterface fresh;fresh.netContext=&core;unsigned k=EXTENDED?IPV4_ADDR_LIST_SIZE-1:0;assert(invoke(&fresh,k,IPV4_BROADCAST_ADDR)==NO_ERROR && fresh.ipv4Context.addrList[k].addr==IPV4_BROADCAST_ADDR && fresh.ipv4Context.addrList[k].state==IPV4_ADDR_STATE_VALID && fresh.ipv4Context.addrList[k].conflict==FALSE);calls++;
 assert(invoke(&fresh,k,0)==NO_ERROR && fresh.ipv4Context.addrList[k].addr==0 && fresh.ipv4Context.addrList[k].state==IPV4_ADDR_STATE_INVALID && fresh.ipv4Context.addrList[k].conflict==FALSE);calls++;
 assert(calls==EXPECTED);printf("actual_calls=%lu; capacity=%u; full16bit-derived32bit patterns, valid/out-of-range indices, NULL priority, multicast boundaries, broadcast acceptance, fresh fields, readonly error/interface contexts, full interface/core frames\n",calls,IPV4_ADDR_LIST_SIZE);
}
''';source=source.replace('BAD_INDEX_CONTROL','assert(invoke((NetInterface *)&readonly_iface,IPV4_ADDR_LIST_SIZE,0)==ERROR_OUT_OF_RANGE);calls++;' if ex else '').replace('INDEX_ARGUMENT','index,' if ex else '').replace('FUNCTION',fn).replace('EXTENDED',str(int(ex))).replace('CAPACITY',str(args.capacity)).replace('INDEX_COUNT',str(index_count)).replace('EXPECTED',str(expected));control.write_text(source);extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
 assert 'actual_calls='+str(expected)+';' in (d/'run.log').read_text();res={'function':fn,'capacity':args.capacity,'actual_calls':expected,'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,(d/'run.log').read_text(),flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'capacity':args.capacity})
