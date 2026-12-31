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
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
_Static_assert(ARP_MAX_PENDING_PACKETS==2,"measured pending capacity");

_Static_assert(IPV4_STATS_SUPPORT==ENABLED && NET_IF_STATS_SUPPORT==DISABLED,"measured IPv4 enabled / interface stats disabled");

_Static_assert(ETH_VLAN_SUPPORT==ENABLED && ETH_VMAN_SUPPORT==ENABLED && ETH_PORT_TAGGING_SUPPORT==ENABLED,"measured tags");

_Static_assert(sizeof(EthHeader)==14 && sizeof(VlanTag)==4,"actual packed extents");

static NetInterface iface;

static NetContext context;

static ArpCacheEntry entry;

static int mode,observing;

static unsigned int frees,stats,sends,clocks,positive;

static unsigned int frames;

static uintptr_t addresses[2];

static uint8_t expected[2][64];

static NetTxAncillary expected_ancillary[2];

static error_t expected_error;

static size_t original_offset,frame_length;

static int formatted;

extern void __real_ipv4UpdateOutStats(NetInterface*,Ipv4Addr,size_t);

extern error_t __real_ethSendFrame(NetInterface*,const MacAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*);

extern void __real_netBufferFree(NetBuffer*);

extern systime_t __real_osGetSystemTime(void);

void __wrap_ipv4UpdateOutStats(NetInterface *i,Ipv4Addr ip,size_t n){
if(observing){
assert(i==&iface && ip==entry.ipAddr && n==64-original_offset);
assert(stats==sends && sends==frees);
stats++;

}__real_ipv4UpdateOutStats(i,ip,n);

}
error_t __wrap_ethSendFrame(NetInterface *i,const MacAddr *mac,uint16_t type,NetBuffer *b,size_t off,NetTxAncillary *a){
if(observing){
assert(stats==sends+1 && sends==frees);
assert(i==&iface && mac==&entry.macAddr && type==ETH_TYPE_IPV4);
assert((uintptr_t)b==addresses[sends] && off==original_offset);

}error_t r=__real_ethSendFrame(i,mac,type,b,off,a);
if(observing){
assert(r==expected_error);
assert(memcmp(a,&expected_ancillary[sends],sizeof(*a))==0);
sends++;

}return r;

}
void __wrap_netBufferFree(NetBuffer *b){
if(observing){
assert(stats==sends && sends==frees+1);
assert((uintptr_t)b==addresses[frees]);
assert(netBufferGetLength(b)==64);
assert(memcmp(netBufferAt(b,0,64),expected[frees],64)==0);
frees++;

}__real_netBufferFree(b);

}
systime_t __wrap_osGetSystemTime(void){
systime_t t=__real_osGetSystemTime();
if(observing){
assert(stats==sends+1);
clocks++;
assert(t==123);

}return t;

}
#define SAME(a,b) _Static_assert(__builtin_types_compatible_p(__typeof__(&(a)),__typeof__(&(b))),"delegate type")
SAME(ipv4UpdateOutStats,__real_ipv4UpdateOutStats);
SAME(ipv4UpdateOutStats,__wrap_ipv4UpdateOutStats);

SAME(ethSendFrame,__real_ethSendFrame);
SAME(ethSendFrame,__wrap_ethSendFrame);

SAME(netBufferFree,__real_netBufferFree);
SAME(netBufferFree,__wrap_netBufferFree);

SAME(osGetSystemTime,__real_osGetSystemTime);
SAME(osGetSystemTime,__wrap_osGetSystemTime);

static void boundary(NetInterface *i){
(void)i;
fputs("ABORT_NIC_DISABLE_IRQ\n",stderr);
abort();

}
static const NicDriver excluded_driver={
.type=NIC_TYPE_LOOPBACK,.autoPadding=TRUE,.autoCrcCalc=TRUE,.disableIrq=boundary
};

_Static_assert(__builtin_types_compatible_p(__typeof__(((NicDriver*)0)->disableIrq),__typeof__(&boundary)),"excluded callback type");

static void setup(void){
memset(&iface,0,sizeof(iface));
memset(&context,0,sizeof(context));
memset(&entry,0,sizeof(entry));
iface.netContext=&context;
context.interfaces=&iface;
context.numInterfaces=1;
iface.macAddr=(MacAddr){
.b={
2,10,20,30,40,50
}
};
entry.state=ARP_STATE_INCOMPLETE;
entry.ipAddr=IPV4_ADDR(10,0,0,1);
entry.macAddr=(MacAddr){
.b={
2,3,4,5,6,7
}
};
systemTicks=123;
frees=stats=sends=clocks=0;
observing=0;

}
static void be16(uint8_t *p,unsigned int v){
p[0]=(uint8_t)(v>>8);
p[1]=(uint8_t)v;

}
static void oracle(unsigned int n,size_t off,unsigned int tag,unsigned int src,unsigned int port){
size_t cursor=off;
unsigned int type=0x0800;
formatted=0;
expected_error=ERROR_INVALID_PARAMETER;
frame_length=0;
for(unsigned int k=0;
k<n;
k++){
memset(expected[k],0xa5+(int)k,64);
expected_ancillary[k]=entry.queue[k].ancillary;
if(port)expected_ancillary[k].port=5;

}
 for(unsigned int bit=0;
bit<2;
bit++){
if(!(tag&(1U<<bit)))continue;
if(cursor<4)return;
cursor-=4;
unsigned int tci=bit?((5U<<13)|9):((3U<<13)|(1U<<12)|7);
for(unsigned int k=0;
k<n;
k++){
be16(expected[k]+cursor,tci);
be16(expected[k]+cursor+2,type);

}type=bit?0x88a8:0x8100;

}
 for(unsigned int k=0;
k<n;
k++)if(!src)expected_ancillary[k].srcMacAddr=iface.macAddr;

 if(cursor<14)return;
cursor-=14;
for(unsigned int k=0;
k<n;
k++){
memcpy(expected[k]+cursor,entry.macAddr.b,6);
memcpy(expected[k]+cursor+6,expected_ancillary[k].srcMacAddr.b,6);
be16(expected[k]+cursor+12,type);

}formatted=1;
frame_length=64-cursor;
expected_error=ERROR_INVALID_INTERFACE;


}
static void run_packet(unsigned int n,size_t off,unsigned int tag,unsigned int dst,unsigned int src,unsigned int port){
setup();
original_offset=off;
iface.vlanId=(tag&1)?7:0;
iface.vmanId=(tag&2)?9:0;
iface.port=port?5:0;
if(dst==1){
entry.ipAddr=IPV4_ADDR(255,255,255,255);
memset(entry.macAddr.b,255,6);

}if(dst==2){
entry.ipAddr=IPV4_ADDR(224,0,0,1);
entry.macAddr.b[0]=1;

}entry.queueSize=n;
for(unsigned int k=0;
k<n;
k++){
NetBuffer *b=netBufferAlloc(64);
assert(b!=NULL);
memset(netBufferAt(b,0,64),0xa5+(int)k,64);
entry.queue[k].buffer=b;
addresses[k]=(uintptr_t)b;
entry.queue[k].offset=off;
entry.queue[k].ancillary.vlanPcp=3;
entry.queue[k].ancillary.vlanDei=1;
entry.queue[k].ancillary.vmanPcp=5;
entry.queue[k].ancillary.vmanDei=0;
if(src)entry.queue[k].ancillary.srcMacAddr=(MacAddr){
.b={
2,9,8,7,6,5
}
};

}oracle(n,off,tag,src,port);
observing=1;
arpSendQueuedPackets(&iface,&entry);
observing=0;
assert(entry.queueSize==0 && entry.state==ARP_STATE_INCOMPLETE);
assert(frees==n && stats==n && sends==n);
assert(clocks==(formatted?n:0));
assert(context.entropy==(formatted?123*n:0));
assert(iface.ipv4IfStats.outTransmits==n && context.ipv4SystemStats.outTransmits==n);
assert(iface.ipv4IfStats.outOctets==(uint64_t)n*(64-off));
assert(context.ipv4SystemStats.outOctets==iface.ipv4IfStats.outOctets);
assert(iface.ipv4IfStats.outBcastPkts==(dst==1?n:0));
assert(iface.ipv4IfStats.outMcastPkts==(dst==2?n:0));
assert(iface.ipv4IfStats.outMcastOctets==(dst==2?(uint64_t)n*(64-off):0));
assert(context.ipv4SystemStats.outBcastPkts==iface.ipv4IfStats.outBcastPkts);
assert(context.ipv4SystemStats.outMcastPkts==iface.ipv4IfStats.outMcastPkts);
assert(context.ipv4SystemStats.outMcastOctets==iface.ipv4IfStats.outMcastOctets);
#if (NET_IF_STATS_SUPPORT == ENABLED)
assert(iface.ifStats.outOctets==(formatted?(uint64_t)n*frame_length:0));
assert(iface.ifStats.outUcastPkts==(formatted&&dst==0?n:0));
assert(iface.ifStats.outNUcastPkts==(formatted&&dst!=0?n:0));
assert(iface.ifStats.outBroadcastPkts==(formatted&&dst==1?n:0));
assert(iface.ifStats.outMulticastPkts==(formatted&&dst==2?n:0));
#endif
for(unsigned int k=0;
k<n;
k++){
assert(entry.queue[k].offset==off);
assert(memcmp(&entry.queue[k].ancillary,&expected_ancillary[k],sizeof(NetTxAncillary))==0);

}positive++;
frames+=formatted?n:0;

}
static void quiet(void){
const ArpState states[]={
ARP_STATE_NONE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77
};
const unsigned int counts[]={
0,1,2,UINT_MAX
};
for(unsigned int s=0;
s<7;
s++)for(unsigned int c=0;
c<4;
c++){
ArpCacheEntry q,expected_q;
memset(&q,0xa5,sizeof(q));
q.state=states[s];
q.queueSize=counts[c];
memcpy(&expected_q,&q,sizeof(q));
expected_q.queueSize=0;
arpSendQueuedPackets(NULL,&q);
assert(memcmp(&q,&expected_q,sizeof(q))==0);
positive++;

}ArpCacheEntry q;
q.state=ARP_STATE_INCOMPLETE;
q.queueSize=0;
arpSendQueuedPackets(NULL,&q);
assert(q.queueSize==0 && q.state==ARP_STATE_INCOMPLETE);
positive++;

}
static void control(int m){
setup();
if(m==1)arpSendQueuedPackets(NULL,NULL);
else if(m==2){
void *p=malloc(1);
arpSendQueuedPackets(NULL,p);

}else if(m==3){
long z=sysconf(_SC_PAGESIZE);
void *p=mmap(NULL,(size_t)z,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
assert(p!=MAP_FAILED);
((ArpCacheEntry*)p)->state=ARP_STATE_NONE;
assert(mprotect(p,(size_t)z,PROT_READ)==0);
arpSendQueuedPackets(NULL,p);

}else if(m==9)boundary(&iface);
else if(m==11){
ArpCacheEntry *p=malloc(sizeof(*p));
assert(p);
p->state=ARP_STATE_NONE;
osFreeMem(p);
arpSendQueuedPackets(NULL,p);

}else if(m>=12){
run_packet(1,14,0,0,0,0);
if(m==12)assert(entry.queueSize!=0 && "FALSE_QUEUE_NONEMPTY");
if(m==13)assert(expected_error==NO_ERROR && "FALSE_NIC_SUCCESS");
if(m==14)assert(stats==0 && "FALSE_NO_IP_STATS");
if(m==15)assert(frames==0 && "FALSE_NO_HEADER");
if(m==16)assert(frees==0 && "FALSE_NO_FREE");

}else{
entry.queueSize=(m==5?2:(m==6?3:1));
NetBuffer borrowed;
for(unsigned int k=0;
k<(entry.queueSize>2?2:entry.queueSize);
k++){
entry.queue[k].buffer=netBufferAlloc(64);
assert(entry.queue[k].buffer);
memset(netBufferAt(entry.queue[k].buffer,0,64),0,64);
entry.queue[k].offset=14;

}if(m==5){
netBufferFree(entry.queue[1].buffer);
entry.queue[1].buffer=entry.queue[0].buffer;

}if(m==7){
netBufferFree(entry.queue[0].buffer);
memset(&borrowed,0,sizeof(borrowed));
entry.queue[0].buffer=&borrowed;
entry.queue[0].offset=0;

}if(m==8){
iface.nicDriver=&excluded_driver;
iface.configured=TRUE;

}if(m==10)entry.queue[0].offset=SIZE_MAX;
arpSendQueuedPackets(m==4?NULL:&iface,&entry);

}fputs("CONTROL_RETURNED\n",stderr);
exit(99);

}
int main(int argc,char **argv){
if(argc>1){
mode=atoi(argv[1]);
control(mode);
return 99;

}quiet();
const size_t offsets[]={
0,3,4,13,14,22,64
};
for(unsigned int n=1;
n<=2;
n++)for(unsigned int o=0;
o<7;
o++)for(unsigned int t=0;
t<4;
t++)for(unsigned int d=0;
d<3;
d++)for(unsigned int s=0;
s<2;
s++)for(unsigned int p=0;
p<2;
p++)run_packet(n,offsets[o],t,d,s,p);
assert(positive==701);
printf("POSITIVE=%u QUIET=29 MATRIX=672\n",positive);
return 0;

}
