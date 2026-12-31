#define _GNU_SOURCE
#include <unistd.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "core/nic.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
_Static_assert(ARP_CACHE_SIZE==8 && ARP_MAX_PENDING_PACKETS==2,"Measured table sizes");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && sizeof(systime_t)==4 && sizeof(MacAddr)==6,"Measured backend and MAC");
#ifdef ARP_CHANGE_STATE_HOOK
#error Unmeasured state hook
#endif
static NetInterface iface;
static NetContext context;
static unsigned positive,clocks,source_checks;
static int observe;
static error_t observed_source_result;
systime_t __real_osGetSystemTime(void);
systime_t __wrap_osGetSystemTime(void){if(observe)clocks++;return __real_osGetSystemTime();}
error_t __real_ipv4SelectSourceAddr(NetContext*,NetInterface**,Ipv4Addr,Ipv4Addr*);
error_t __wrap_ipv4SelectSourceAddr(NetContext*c,NetInterface**i,Ipv4Addr d,Ipv4Addr*s){error_t r=__real_ipv4SelectSourceAddr(c,i,d,s);if(observe){source_checks++;observed_source_result=r;}return r;}
_Static_assert(_Generic(&arpResolve,error_t(*)(NetInterface*,Ipv4Addr,MacAddr*):1,default:0),"Target prototype");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__real_osGetSystemTime)),"Actual clock prototype");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__wrap_osGetSystemTime)),"Exact clock delegate");
_Static_assert(__builtin_types_compatible_p(__typeof__(&ipv4SelectSourceAddr),__typeof__(&__real_ipv4SelectSourceAddr)),"Actual selector prototype");
_Static_assert(__builtin_types_compatible_p(__typeof__(&ipv4SelectSourceAddr),__typeof__(&__wrap_ipv4SelectSourceAddr)),"Exact selector delegate");
_Static_assert(_Generic(&systemTicks,volatile systime_t*:1,default:0),"Actual volatile clock object");
static void setup(void){
 memset(&iface,0xa5,sizeof(iface));memset(&context,0xa5,sizeof(context));
 iface.netContext=&context;context.numInterfaces=0;iface.enableArp=FALSE;
 clocks=0;source_checks=0;observe=0;observed_source_result=NO_ERROR;systemTicks=123;
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++){
  iface.arpCache[k].state=ARP_STATE_PERMANENT;iface.arpCache[k].ipAddr=100+k;
  iface.arpCache[k].timestamp=40+k;iface.arpCache[k].queueSize=0;
  for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[k].macAddr.b[j]=(uint8_t)(10*k+j);
 }
}
static void check(unsigned slot,ArpState state,Ipv4Addr ip){
 setup();iface.arpCache[slot].state=state;iface.arpCache[slot].ipAddr=ip;
 NetInterface expected;NetContext ctx;MacAddr out,before;
 memcpy(&expected,&iface,sizeof(expected));memcpy(&ctx,&context,sizeof(ctx));memset(&out,0xda,sizeof(out));before=out;
 if(state==ARP_STATE_STALE){expected.arpCache[slot].state=ARP_STATE_DELAY;expected.arpCache[slot].timestamp=123;expected.arpCache[slot].timeout=ARP_DELAY_FIRST_PROBE_TIME;}
 observe=1;error_t result=arpResolve(&iface,ip,&out);observe=0;
 assert(result==(state==ARP_STATE_INCOMPLETE?ERROR_IN_PROGRESS:NO_ERROR));
 assert(memcmp(&out,state==ARP_STATE_INCOMPLETE?&before:&expected.arpCache[slot].macAddr,sizeof(out))==0);
 assert(clocks==(state==ARP_STATE_STALE?1u:0u) && source_checks==0);
 assert(memcmp(&iface,&expected,sizeof(iface))==0 && memcmp(&context,&ctx,sizeof(context))==0);positive++;
}
static void create_case(int evict){
 setup();iface.enableArp=TRUE;
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)iface.arpCache[k].state=evict?ARP_STATE_REACHABLE:ARP_STATE_NONE;
 NetInterface expected;NetContext ctx;memcpy(&expected,&iface,sizeof(expected));memcpy(&ctx,&context,sizeof(ctx));
 memset(&expected.arpCache[0],0,sizeof(ArpCacheEntry));expected.arpCache[0].ipAddr=777;expected.arpCache[0].state=ARP_STATE_INCOMPLETE;
 expected.arpCache[0].timestamp=123;expected.arpCache[0].timeout=ARP_REQUEST_TIMEOUT;
 observe=1;error_t r=arpResolve(&iface,777,NULL);observe=0;
 assert(r==ERROR_IN_PROGRESS && clocks==(evict?3u:2u) && source_checks==1 && observed_source_result==ERROR_NO_ADDRESS);
 assert(memcmp(&expected,&iface,sizeof(iface))==0 && memcmp(&ctx,&context,sizeof(context))==0);positive++;
}
static void quiet(void){
 setup();for(unsigned k=0;k<ARP_CACHE_SIZE;k++)iface.arpCache[k].state=ARP_STATE_NONE;
 observe=1;assert(arpResolve(&iface,777,NULL)==ERROR_INVALID_ADDRESS);observe=0;assert(clocks==0);positive++;
 static const NetInterface readonly_pending={.arpCache={{.state=ARP_STATE_INCOMPLETE,.ipAddr=777}}};
 setup();observe=1;assert(arpResolve((NetInterface*)&readonly_pending,777,NULL)==ERROR_IN_PROGRESS);observe=0;assert(clocks==0);positive++;
 setup();iface.enableArp=TRUE;observe=1;assert(arpResolve(&iface,777,NULL)==ERROR_OUT_OF_RESOURCES);observe=0;assert(clocks==1 && source_checks==0);positive++;
 setup();iface.arpCache[0].state=ARP_STATE_INCOMPLETE;iface.arpCache[0].ipAddr=777;iface.arpCache[1].ipAddr=777;
 observe=1;assert(arpResolve(&iface,777,NULL)==ERROR_IN_PROGRESS);observe=0;assert(clocks==0 && iface.arpCache[1].state==ARP_STATE_PERMANENT);positive++;
 setup();iface.arpCache[0].ipAddr=777;MacAddr saved=iface.arpCache[0].macAddr;
 assert(arpResolve(&iface,777,&iface.arpCache[0].macAddr)==NO_ERROR && memcmp(&saved,&iface.arpCache[0].macAddr,sizeof(saved))==0);positive++;
 create_case(0);create_case(1);
 NetInterface sparse;sparse.arpCache[0].state=ARP_STATE_INCOMPLETE;sparse.arpCache[0].ipAddr=777;
 assert(arpResolve(&sparse,777,NULL)==ERROR_IN_PROGRESS);positive++;
 static const NetInterface readonly_cached={.arpCache={{.state=ARP_STATE_PERMANENT,.ipAddr=777,.macAddr={.b={1,2,3,4,5,6}}}}};MacAddr output;
 assert(arpResolve((NetInterface*)&readonly_cached,777,&output)==NO_ERROR && output.b[0]==1 && output.b[5]==6);positive++;
 setup();iface.arpCache[0].ipAddr=777;NetInterface expected;memcpy(&expected,&iface,sizeof(expected));expected.arpCache[1].macAddr=iface.arpCache[0].macAddr;
 assert(arpResolve(&iface,777,&iface.arpCache[1].macAddr)==NO_ERROR && memcmp(&iface,&expected,sizeof(iface))==0);positive++;
}
static void controls(int m){
 setup();iface.arpCache[0].ipAddr=777;
 fprintf(stderr,"CONTROL_LAYOUT mode=%d interface=%zu cache=%zu state=%zu mac=%zu\n",m,sizeof(NetInterface),offsetof(NetInterface,arpCache),offsetof(ArpCacheEntry,state),sizeof(MacAddr));
 if(m==1){void*p=malloc(1);assert(p);MacAddr out;arpResolve(p,777,&out);}
 else if(m==2){arpResolve(NULL,777,NULL);}
 else if(m==3){arpResolve(&iface,777,NULL);}
 else if(m==4){NetInterface*p=malloc(sizeof(*p));assert(p);memcpy(p,&iface,sizeof(*p));osFreeMem(p);MacAddr out;arpResolve(p,777,&out);}
 else if(m==5){long page=sysconf(_SC_PAGESIZE);assert(page>0);void*p=mmap(NULL,(size_t)page,PROT_READ,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);arpResolve(&iface,777,p);}
 else if(m==6){iface.arpCache[0].state=ARP_STATE_INCOMPLETE;assert(arpResolve(&iface,777,NULL)==NO_ERROR && "FALSE_PENDING_SUCCESS");}
 else if(m==7){iface.enableArp=TRUE;assert(arpResolve(&iface,999,NULL)==ERROR_IN_PROGRESS && "FALSE_PERMANENT_EVICTION");}
 else if(m==8){create_case(0);assert(source_checks==0 && "FALSE_NO_REQUEST");}
 else if(m==9){check(0,ARP_STATE_STALE,777);assert(iface.arpCache[0].state==ARP_STATE_STALE && "FALSE_STALE_RETAINED");}
 else if(m==10){iface.arpCache[0].state=ARP_STATE_INCOMPLETE;iface.arpCache[1].ipAddr=777;assert(arpResolve(&iface,777,NULL)==NO_ERROR && "FALSE_DUPLICATE_SKIPPED");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char**argv){
 if(argc>1){controls(atoi(argv[1]));return 99;}quiet();
 const ArpState states[]={ARP_STATE_INCOMPLETE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77};
 const Ipv4Addr ips[]={0,777,UINT32_MAX};
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)for(unsigned s=0;s<7;s++)for(unsigned ip=0;ip<3;ip++)check(k,states[s],ips[ip]);
 assert(positive==178);printf("POSITIVE=%u QUIET=10 MATRIX=168\n",positive);return 0;
}
