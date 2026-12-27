"""Exercise actual Ethernet input/output statistics and ordered destination reads."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NET_IF_STATS_SUPPORT==ENABLED && sizeof(MacAddr)==6 && sizeof(size_t)==8,"Enabled stats/x86_64 layout");
typedef struct { uint64_t before[2];NetInterface interface;uint64_t after[2]; } Embedded;
static Embedded object,expected;static unsigned long regular,aliases,partial,postwrite_changes;
static uint64_t add64(uint64_t a,uint64_t b){return b>UINT64_MAX-a?b-(UINT64_MAX-a)-1:a+b;}
static unsigned kind(const unsigned char *p){unsigned broad=1;for(unsigned i=0;i<6;i++)broad &= p[i]==255;return broad?2:(p[0]%2?1:0);}
static void oracle(NetInterface *i,unsigned k,int out,size_t length){
 if(out){
  if(k){i->ifStats.outNUcastPkts=i->ifStats.outNUcastPkts==UINT32_MAX?0:i->ifStats.outNUcastPkts+1;if(k==2)i->ifStats.outBroadcastPkts=add64(i->ifStats.outBroadcastPkts,1);else i->ifStats.outMulticastPkts=add64(i->ifStats.outMulticastPkts,1);}else i->ifStats.outUcastPkts=add64(i->ifStats.outUcastPkts,1);
 }else{
  if(k){i->ifStats.inNUcastPkts=i->ifStats.inNUcastPkts==UINT32_MAX?0:i->ifStats.inNUcastPkts+1;if(k==2)i->ifStats.inBroadcastPkts=add64(i->ifStats.inBroadcastPkts,1);else i->ifStats.inMulticastPkts=add64(i->ifStats.inMulticastPkts,1);}else i->ifStats.inUcastPkts=add64(i->ifStats.inUcastPkts,1);
 }
 (void)length;
}
static void init(uint32_t s){memset(&object,s&255,sizeof object);uint64_t v=((uint64_t)s<<48)|((uint64_t)s<<32)|((uint64_t)s<<16)|s;
 object.interface.ifStats.inNUcastPkts=UINT32_MAX-s;object.interface.ifStats.outNUcastPkts=UINT32_MAX-s;
 object.interface.ifStats.inUcastPkts=v;object.interface.ifStats.inBroadcastPkts=UINT64_MAX-s;object.interface.ifStats.inMulticastPkts=v;
 object.interface.ifStats.outUcastPkts=v;object.interface.ifStats.outBroadcastPkts=UINT64_MAX-s;object.interface.ifStats.outMulticastPkts=v;object.interface.ifStats.outOctets=UINT64_MAX-s;}
static void check(uint32_t s,const MacAddr *mac,int out,size_t length){init(s);memcpy(&expected,&object,sizeof object);if(out)expected.interface.ifStats.outOctets=add64(expected.interface.ifStats.outOctets,length);oracle(&expected.interface,kind(mac->b),out,length);if(out)ethUpdateOutStats(&object.interface,mac,length);else ethUpdateInStats(&object.interface,mac);assert(!memcmp(&object,&expected,sizeof object));regular++;}
int main(void){
 static const MacAddr broad={{{255,255,255,255,255,255}}};const size_t lens[]={0,1,2,SIZE_MAX,((size_t)1<<32)};
 for(uint32_t s=0;s<65536;s++){
  MacAddr mac={{{s&255,s>>8,255,255,255,255}}};
  for(int out=0;out<2;out++){check(s,&mac,out,lens[s%5]);check(s,&broad,out,lens[s%5]);}
  for(unsigned k=0;k<4;k++){
   size_t offsets[]={offsetof(Embedded,interface.ifStats.outOctets),offsetof(Embedded,interface.ifStats.outNUcastPkts),offsetof(Embedded,interface.ifStats.inUcastPkts),offsetof(Embedded,interface.ifStats.outMulticastPkts)};size_t off=offsets[k];int out=k!=2;size_t len=lens[s%5];init(s);unsigned char *p=(unsigned char*)&object+off;p[0]=s&255;p[1]=s>>8;p[2]=p[3]=p[4]=p[5]=255;memcpy(&expected,&object,sizeof object);unsigned initial=kind(p);
   if(out)expected.interface.ifStats.outOctets=add64(expected.interface.ifStats.outOctets,len);unsigned selected=kind((unsigned char*)&expected+off);postwrite_changes+=initial!=selected;oracle(&expected.interface,selected,out,len);
   if(out)ethUpdateOutStats(&object.interface,(const MacAddr*)p,len);else ethUpdateInStats(&object.interface,(const MacAddr*)p);assert(!memcmp(&object,&expected,sizeof object));aliases++;
  }
 }
 for(int out=0;out<2;out++)for(unsigned k=0;k<3;k++){
  NetInterface i;MacAddr mac={{{k==2?255:(k==1?1:2),k==2?255:0,k==2?255:0,k==2?255:0,k==2?255:0,k==2?255:0}}};
  if(out){i.ifStats.outOctets=UINT64_MAX;if(k){i.ifStats.outNUcastPkts=UINT32_MAX;if(k==2)i.ifStats.outBroadcastPkts=UINT64_MAX;else i.ifStats.outMulticastPkts=UINT64_MAX;}else i.ifStats.outUcastPkts=UINT64_MAX;ethUpdateOutStats(&i,&mac,1);assert(i.ifStats.outOctets==0);if(k){assert(i.ifStats.outNUcastPkts==0);assert((k==2?i.ifStats.outBroadcastPkts:i.ifStats.outMulticastPkts)==0);}else assert(i.ifStats.outUcastPkts==0);
  }else{if(k){i.ifStats.inNUcastPkts=UINT32_MAX;if(k==2)i.ifStats.inBroadcastPkts=UINT64_MAX;else i.ifStats.inMulticastPkts=UINT64_MAX;}else i.ifStats.inUcastPkts=UINT64_MAX;ethUpdateInStats(&i,&mac);if(k){assert(i.ifStats.inNUcastPkts==0);assert((k==2?i.ifStats.inBroadcastPkts:i.ifStats.inMulticastPkts)==0);}else assert(i.ifStats.inUcastPkts==0);}partial++;
 }
 assert(postwrite_changes>0);printf("regular=%lu; aliases=%lu; partial=%lu; postwrite_changes=%lu; actual bodies and original MAC constant, independent ordered arithmetic oracle, whole-object frames passed\n",regular,aliases,partial,postwrite_changes);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','core/ethernet.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|aliases|partial|postwrite_changes)=(\d+);',s)};assert len(counts)==4;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
