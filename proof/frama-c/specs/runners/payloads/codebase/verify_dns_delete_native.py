"""ASan/UBSan DNS deletion with the original UDP removal body and an independent table/frame oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "dns/dns_cache.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned long calls;
static unsigned invoked;
static void callback(NetInterface *i,const IpPseudoHeader *p,const UdpHeader *h,const NetBuffer *b,size_t o,const NetRxAncillary *a,void *v){(void)i;(void)p;(void)h;(void)b;(void)o;(void)a;(void)v;invoked++;}
static NetContext context,expected_context;
static NetInterface interfaces[2],expected_interfaces[2];
static DnsCacheEntry standalone,expected_entry;
static const NetContext readonly_context={0};
static void check(DnsState state,uint16_t port,unsigned pattern,unsigned embedded,unsigned seed){
 memset(&context,seed,sizeof context);memset(interfaces,seed+1,sizeof interfaces);interfaces[0].netContext=&context;
 for(unsigned k=0;k<UDP_CALLBACK_TABLE_SIZE;k++){
  UdpRxCallbackEntry *e=&context.udpCallbackTable[k];e->callback=NULL;
  if(pattern==1 && k==port%UDP_CALLBACK_TABLE_SIZE){e->callback=callback;e->port=port;e->interface=&interfaces[0];}
  if(pattern==2){e->callback=callback;e->port=(k%2==0)?port:(uint16_t)(port+1);e->interface=&interfaces[0];}
  if(pattern==3){e->callback=callback;e->port=port;e->interface=(k%2==0)?&interfaces[1]:interfaces+2;}
 }
 DnsCacheEntry *entry=embedded?&context.dnsCache[0]:&standalone;memset(entry,seed+2,sizeof *entry);entry->state=state;entry->port=port;entry->interface=&interfaces[0];
 memcpy(&expected_context,&context,sizeof context);memcpy(expected_interfaces,interfaces,sizeof interfaces);memcpy(&expected_entry,entry,sizeof *entry);
 if(state==DNS_STATE_IN_PROGRESS && port!=0){
  for(unsigned k=0;k<UDP_CALLBACK_TABLE_SIZE;k++){
   UdpRxCallbackEntry *e=&expected_context.udpCallbackTable[k];
   if(e->callback && e->port==port && e->interface==&interfaces[0])e->callback=NULL;
  }
 }
 if(embedded){expected_context.dnsCache[0].state=DNS_STATE_NONE;expected_context.dnsCache[0].refCount=0;}
 else{expected_entry.state=DNS_STATE_NONE;expected_entry.refCount=0;}
 dnsDeleteEntry(entry);calls++;
 assert(entry->state==DNS_STATE_NONE && entry->refCount==0 && !invoked);
 assert(!memcmp(&context,&expected_context,sizeof context) && !memcmp(interfaces,expected_interfaces,sizeof interfaces));
 if(!embedded)assert(!memcmp(entry,&expected_entry,sizeof *entry));
}
int main(void){
 for(uint32_t port=0;port<=UINT16_MAX;port++)for(unsigned pattern=0;pattern<4;pattern++)for(unsigned embedded=0;embedded<2;embedded++)check(DNS_STATE_IN_PROGRESS,port,pattern,embedded,port);
 const DnsState states[]={DNS_STATE_NONE,DNS_STATE_IN_PROGRESS,DNS_STATE_RESOLVED,DNS_STATE_FAILED,(DnsState)UINT32_MAX,(DnsState)INT32_MAX,(DnsState)2147483648U};
 const uint16_t ports[]={0,1,53,UINT16_MAX};
 for(unsigned i=0;i<7;i++)for(unsigned p=0;p<4;p++)for(unsigned mode=0;mode<4;mode++)for(unsigned embedded=0;embedded<2;embedded++)check(states[i],ports[p],mode,embedded,i+p);
 for(unsigned seed=0;seed<256;seed++){
  memset(&standalone,seed,sizeof standalone);standalone.state=DNS_STATE_IN_PROGRESS;standalone.port=(uint16_t)(seed+1);standalone.interface=&interfaces[0];interfaces[0].netContext=(NetContext *)&readonly_context;memcpy(&expected_entry,&standalone,sizeof standalone);expected_entry.state=DNS_STATE_NONE;expected_entry.refCount=0;dnsDeleteEntry(&standalone);calls++;assert(!memcmp(&standalone,&expected_entry,sizeof standalone) && !invoked);
 }
 DnsCacheEntry partial;partial.state=DNS_STATE_NONE;dnsDeleteEntry(&partial);calls++;assert(partial.state==DNS_STATE_NONE && partial.refCount==0);
 partial.state=DNS_STATE_IN_PROGRESS;partial.port=0;dnsDeleteEntry(&partial);calls++;assert(partial.state==DNS_STATE_NONE && partial.refCount==0);
 partial.state=DNS_STATE_IN_PROGRESS;partial.port=UINT16_MAX;partial.interface=NULL;dnsDeleteEntry(&partial);calls++;assert(partial.state==DNS_STATE_NONE && partial.refCount==0);
 dnsDeleteEntry(NULL);calls++;
 assert(calls==524772UL);printf("actual_calls=%lu; every16bitport, duplicate/all-miss/empty tables, embedded/standalone entries, readonly empty contexts, partial fields and full frames passed; callbacks never invoked\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['dns/dns_cache.c','core/udp.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=524772;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':524772,'scope':'Actual DNS and UDP bodies; all65536 ports; four table shapes; standalone/embedded cache entries; multiple enum representations; readonly empty contexts; partial short-circuit fields; full context/interface/entry frames; callback invocations remain zero.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
