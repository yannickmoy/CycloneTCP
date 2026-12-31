#define _GNU_SOURCE
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "core/nic.h"
#include "core/ethernet.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
_Static_assert(ARP_CACHE_SIZE == 8 && ARP_MAX_PENDING_PACKETS == 2,"measured cache/queue capacities");
_Static_assert(IPV4_STATS_SUPPORT == ENABLED && NET_IF_STATS_SUPPORT == DISABLED,"measured statistics");
static NetInterface add_iface;
static NetContext add_context;
static unsigned positive, frees, stats, sends, clocks;
static uintptr_t allocated[2];
static unsigned pending_count;
static int observe;
extern void __real_ipv4UpdateOutStats(NetInterface*,Ipv4Addr,size_t);
extern error_t __real_ethSendFrame(NetInterface*,const MacAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*);
extern void __real_netBufferFree(NetBuffer*);
extern systime_t __real_osGetSystemTime(void);
void __wrap_ipv4UpdateOutStats(NetInterface *i,Ipv4Addr ip,size_t n){
 if(observe){assert(i == &add_iface);assert(n == 50);assert(stats < pending_count);stats++;}
 __real_ipv4UpdateOutStats(i,ip,n);
}
error_t __wrap_ethSendFrame(NetInterface *i,const MacAddr *mac,uint16_t type,NetBuffer *b,size_t off,NetTxAncillary *a){
 if(observe){assert(i == &add_iface && type == ETH_TYPE_IPV4 && off == 14);assert(sends < pending_count && (uintptr_t)b == allocated[sends]);assert(stats == sends+1 && frees == sends);}
 error_t r=__real_ethSendFrame(i,mac,type,b,off,a);
 if(observe){assert(r == ERROR_INVALID_INTERFACE);sends++;}
 return r;
}
void __wrap_netBufferFree(NetBuffer *b){
 if(observe){assert(frees < pending_count && (uintptr_t)b == allocated[frees]);frees++;}
 __real_netBufferFree(b);
}
systime_t __wrap_osGetSystemTime(void){
 systime_t t=__real_osGetSystemTime();if(observe){assert(t == 123);clocks++;}return t;
}
#define SAME(a,b) _Static_assert(__builtin_types_compatible_p(__typeof__(&(a)),__typeof__(&(b))),"exact delegate type")
SAME(ipv4UpdateOutStats,__real_ipv4UpdateOutStats);SAME(ipv4UpdateOutStats,__wrap_ipv4UpdateOutStats);
SAME(ethSendFrame,__real_ethSendFrame);SAME(ethSendFrame,__wrap_ethSendFrame);
SAME(netBufferFree,__real_netBufferFree);SAME(netBufferFree,__wrap_netBufferFree);
SAME(osGetSystemTime,__real_osGetSystemTime);SAME(osGetSystemTime,__wrap_osGetSystemTime);
static void boundary(NetInterface *i){(void)i;fputs("ABORT_NIC_DISABLE_IRQ\n",stderr);abort();}
static const NicDriver excluded_driver={.type=NIC_TYPE_LOOPBACK,.autoPadding=TRUE,.autoCrcCalc=TRUE,.disableIrq=boundary};
_Static_assert(__builtin_types_compatible_p(__typeof__(((NicDriver*)0)->disableIrq),__typeof__(&boundary)),"boundary type");
static void setup(void){
 memset(&add_iface,0,sizeof(add_iface));memset(&add_context,0,sizeof(add_context));
 add_iface.netContext=&add_context;add_context.interfaces=&add_iface;add_context.numInterfaces=1;
 add_iface.macAddr=(MacAddr){.b={2,10,20,30,40,50}};systemTicks=123;
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++){
  add_iface.arpCache[k].state=ARP_STATE_PERMANENT;add_iface.arpCache[k].ipAddr=100+k;
  add_iface.arpCache[k].macAddr=(MacAddr){.b={2,3,4,5,6,(uint8_t)k}};
  add_iface.arpCache[k].timestamp=40+k;add_iface.arpCache[k].timeout=900+k;
  add_iface.arpCache[k].retransmitCount=k;add_iface.arpCache[k].queueSize=0;
 }
 frees=stats=sends=clocks=pending_count=0;observe=0;
}
static void packets(ArpCacheEntry *e,unsigned count){
 pending_count=count;e->queueSize=count;
 for(unsigned k=0;k<count;k++){
  NetBuffer *b=netBufferAlloc(64);assert(b);void *p=netBufferAt(b,0,64);assert(p);memset(p,0xa5,64);
  e->queue[k].buffer=b;e->queue[k].offset=14;memset(&e->queue[k].ancillary,0,sizeof(e->queue[k].ancillary));allocated[k]=(uintptr_t)b;
 }
}
static void check_selected(unsigned slot,Ipv4Addr ip,const MacAddr *expected){
 ArpCacheEntry *e=&add_iface.arpCache[slot];assert(e->state == ARP_STATE_PERMANENT && e->ipAddr == ip);
 assert(memcmp(e->macAddr.b,expected->b,6)==0 && e->timestamp==123 && e->timeout==0 && e->retransmitCount==0 && e->queueSize==0);
}
static void existing(unsigned slot,ArpState state,unsigned count,unsigned alias){
 setup();ArpCacheEntry before[ARP_CACHE_SIZE];ArpCacheEntry *e=&add_iface.arpCache[slot];
 e->state=state;e->ipAddr=777;MacAddr mac={.b={2,9,8,7,6,5}};
 const MacAddr *source=alias==1?&e->macAddr:(alias==2?&add_iface.macAddr:&mac);MacAddr expected=*source;
 if(state==ARP_STATE_INCOMPLETE)packets(e,count);else assert(count==0);
 memcpy(before,add_iface.arpCache,sizeof(before));observe=1;
 error_t r=arpAddStaticEntry(&add_iface,777,source);observe=0;
 assert(r==NO_ERROR);check_selected(slot,777,&expected);
 assert(frees==count && sends==count && stats==count && clocks==count+1);
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)if(k!=slot)assert(memcmp(&before[k],&add_iface.arpCache[k],sizeof(before[k]))==0);
 positive++;
}
static void create(unsigned slot,int evict,unsigned alias,unsigned queued){
 setup();ArpCacheEntry before[ARP_CACHE_SIZE];ArpCacheEntry *e=&add_iface.arpCache[slot];
 e->state=evict?(queued?ARP_STATE_INCOMPLETE:ARP_STATE_STALE):ARP_STATE_NONE;e->timestamp=1;
 MacAddr mac={.b={2,9,8,7,6,5}};const MacAddr *source=alias?&e->macAddr:&mac;MacAddr expected=mac;
 if(alias)memset(&expected,0,sizeof(expected));
 if(queued)packets(e,queued);
 memcpy(before,add_iface.arpCache,sizeof(before));observe=1;error_t r=arpAddStaticEntry(&add_iface,777,source);observe=0;
 assert(r==NO_ERROR);check_selected(slot,777,&expected);
 assert(frees==(evict?queued:0) && sends==0 && stats==0 && clocks==(evict?3:2));
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)if(k!=slot)assert(memcmp(&before[k],&add_iface.arpCache[k],sizeof(before[k]))==0);
 positive++;
}
static void quiet(void){
 MacAddr unused={.b={0xa5,0xa5,0xa5,0xa5,0xa5,0xa5}};assert(arpAddStaticEntry(NULL,0,&unused)==ERROR_INVALID_PARAMETER);positive++;
 assert(arpAddStaticEntry(NULL,0,NULL)==ERROR_INVALID_PARAMETER);positive++;
 NetInterface local;assert(arpAddStaticEntry(&local,0,NULL)==ERROR_INVALID_PARAMETER);positive++;
 static const NetInterface readonly_iface={0};assert(arpAddStaticEntry((NetInterface*)&readonly_iface,0,NULL)==ERROR_INVALID_PARAMETER);positive++;
 setup();ArpCacheEntry before[ARP_CACHE_SIZE];memcpy(before,add_iface.arpCache,sizeof(before));observe=1;
 assert(arpAddStaticEntry(&add_iface,777,&unused)==ERROR_OUT_OF_RESOURCES);observe=0;
 assert(memcmp(before,add_iface.arpCache,sizeof(before))==0 && clocks==1 && frees==0 && sends==0);positive++;
 setup();static const MacAddr readonly_mac={.b={2,9,8,7,6,5}};add_iface.arpCache[0].state=ARP_STATE_NONE;
 assert(arpAddStaticEntry(&add_iface,777,&readonly_mac)==NO_ERROR);check_selected(0,777,&readonly_mac);positive++;
 setup();add_iface.arpCache[0].state=ARP_STATE_REACHABLE;add_iface.arpCache[0].ipAddr=777;add_iface.arpCache[1].ipAddr=777;
 ArpCacheEntry second=add_iface.arpCache[1];assert(arpAddStaticEntry(&add_iface,777,&readonly_mac)==NO_ERROR);assert(memcmp(&second,&add_iface.arpCache[1],sizeof(second))==0);positive++;
}
static void controls(int m){
 setup();MacAddr mac={.b={2,9,8,7,6,5}};add_iface.arpCache[0].state=ARP_STATE_NONE;
 if(m==1){void *p=malloc(1);assert(p);arpAddStaticEntry(p,777,&mac);}
 else if(m==2){add_iface.netContext=NULL;arpAddStaticEntry(&add_iface,777,&mac);}
 else if(m==3){void *p=malloc(1);assert(p);arpAddStaticEntry(&add_iface,777,p);}
 else if(m==4){long n=sysconf(_SC_PAGESIZE);assert(n>0);size_t extent=((sizeof(add_iface)+(size_t)n-1)/(size_t)n)*(size_t)n;void *p=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memcpy(p,&add_iface,sizeof(add_iface));assert(mprotect(p,extent,PROT_READ)==0);arpAddStaticEntry(p,777,&mac);}
 else if(m==5){NetInterface *p=malloc(sizeof(*p));assert(p);memcpy(p,&add_iface,sizeof(*p));osFreeMem(p);arpAddStaticEntry(p,777,&mac);}
 else if(m==6){MacAddr *p=malloc(sizeof(*p));assert(p);*p=mac;osFreeMem(p);arpAddStaticEntry(&add_iface,777,p);}
 else if(m==7)boundary(&add_iface);
 else if(m==8){ArpCacheEntry *e=&add_iface.arpCache[0];e->state=ARP_STATE_INCOMPLETE;e->ipAddr=777;packets(e,1);add_iface.nicDriver=&excluded_driver;add_iface.configured=TRUE;arpAddStaticEntry(&add_iface,777,&mac);}
 else if(m==9){create(0,0,1,0);assert(add_iface.arpCache[0].macAddr.b[0]!=0 && "FALSE_ALIAS_SOURCE_PRESERVED");}
 else if(m==10){existing(0,ARP_STATE_INCOMPLETE,1,0);assert(frees==0 && "FALSE_PENDING_NOT_FREED");}
 else if(m==11){setup();observe=1;assert(arpAddStaticEntry(&add_iface,777,&mac)==ERROR_OUT_OF_RESOURCES);observe=0;assert(clocks==0 && "FALSE_FAILURE_NO_CLOCK");}
 else if(m==12){existing(0,ARP_STATE_STALE,0,0);assert(add_iface.arpCache[0].state!=ARP_STATE_PERMANENT && "FALSE_NOT_PERMANENT");}
 else if(m==13){assert(arpAddStaticEntry(NULL,0,NULL)==NO_ERROR && "FALSE_NULL_SUCCESS");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){
 if(argc>1){controls(atoi(argv[1]));return 99;}quiet();
 const ArpState states[]={ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77};
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)for(unsigned s=0;s<6;s++)for(unsigned a=0;a<3;a++)existing(k,states[s],0,a);
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)for(unsigned n=0;n<3;n++)for(unsigned a=0;a<3;a++)existing(k,ARP_STATE_INCOMPLETE,n,a);
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)for(unsigned a=0;a<2;a++){create(k,0,a,0);for(unsigned n=0;n<3;n++)create(k,1,a,n);}
 assert(positive==287);printf("POSITIVE=%u QUIET=7 EXISTING=216 CREATE=64\n",positive);return 0;
}
