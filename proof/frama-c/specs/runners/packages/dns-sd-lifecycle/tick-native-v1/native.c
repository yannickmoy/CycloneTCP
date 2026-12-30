#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "core/ip.h"
#include "core/net_misc.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <sys/mman.h>
#ifdef NDEBUG
#error Assertions required
#endif
_Static_assert(DNS_SD_RESPONDER_SUPPORT==ENABLED&&MDNS_RESPONDER_SUPPORT==ENABLED&&NET_RTOS_SUPPORT==DISABLED&&NET_MEM_POOL_SUPPORT==DISABLED,"profile");
_Static_assert(sizeof(systime_t)==4&&sizeof(uint_t)==4&&MDNS_PROBE_NUM==3&&MDNS_PROBE_DELAY==250&&MDNS_ANNOUNCE_DELAY==1000,"measured widths and constants");
static unsigned active,clocks,changes,renames,probes,announces,creates,sends,deletes,frees,sets,udps,locks,unlocks,acquires,releases,callbacks;
static unsigned positive,matrix_count,callback_count,readonly_count,error_count,early_count;
static systime_t samples[8];static error_t create_result,send_result,set_result,probe_result,announce_result,udp_results[2];
static uintptr_t allocated_address,freed_address;static unsigned kind,callback_mode;
static NetInterface* original_interface;static DnsSdResponderService alternate[2];
static void reset(void){active=1;clocks=changes=renames=probes=announces=creates=sends=deletes=frees=sets=udps=locks=unlocks=acquires=releases=callbacks=0;allocated_address=freed_address=0;create_result=send_result=set_result=probe_result=announce_result=ERROR_FAILURE;kind=0;callback_mode=0;}
systime_t __real_osGetSystemTime(void);
systime_t __wrap_osGetSystemTime(void){systime_t t=__real_osGetSystemTime();if(active){assert(clocks<8);samples[clocks++]=t;}return t;}
void __real_dnsSdResponderChangeState(DnsSdResponderService*,MdnsState,systime_t);
void __wrap_dnsSdResponderChangeState(DnsSdResponderService*s,MdnsState st,systime_t delay){if(active)changes++;__real_dnsSdResponderChangeState(s,st,delay);}
void __real_dnsSdResponderChangeInstanceName(DnsSdResponderService*);
void __wrap_dnsSdResponderChangeInstanceName(DnsSdResponderService*s){if(active)renames++;__real_dnsSdResponderChangeInstanceName(s);}
error_t __real_dnsSdResponderSendProbe(DnsSdResponderService*);
error_t __wrap_dnsSdResponderSendProbe(DnsSdResponderService*s){if(active){probes++;kind=1;}error_t e=__real_dnsSdResponderSendProbe(s);if(active)probe_result=e;return e;}
error_t __real_dnsSdResponderSendAnnouncement(DnsSdResponderService*);
error_t __wrap_dnsSdResponderSendAnnouncement(DnsSdResponderService*s){if(active){announces++;kind=2;}error_t e=__real_dnsSdResponderSendAnnouncement(s);if(active)announce_result=e;return e;}
error_t __real_mdnsCreateMessage(MdnsMessage*,bool_t);
error_t __wrap_mdnsCreateMessage(MdnsMessage*m,bool_t q){if(active){creates++;assert(q==(kind==2));}error_t e=__real_mdnsCreateMessage(m,q);if(active){create_result=e;if(!e)allocated_address=(uintptr_t)m->buffer;}return e;}
error_t __real_mdnsSendMessage(NetInterface*,const MdnsMessage*,const IpAddr*,uint_t);
error_t __wrap_mdnsSendMessage(NetInterface*i,const MdnsMessage*m,const IpAddr*d,uint_t port){if(active){sends++;assert(d==NULL&&port==MDNS_PORT&&m->length>=12);assert(m->dnsHeader->qdcount==(kind==1?1:0)&&m->dnsHeader->nscount==(kind==1?2:0)&&m->dnsHeader->ancount==(kind==2?4:0)&&m->dnsHeader->arcount==0);}error_t e=__real_mdnsSendMessage(i,m,d,port);if(active)send_result=e;return e;}
void __real_mdnsDeleteMessage(MdnsMessage*);
void __wrap_mdnsDeleteMessage(MdnsMessage*m){if(active){deletes++;assert((uintptr_t)m->buffer==allocated_address);}__real_mdnsDeleteMessage(m);if(active)assert(m->buffer==NULL&&m->length==0);}
void __real_netBufferFree(NetBuffer*);
void __wrap_netBufferFree(NetBuffer*b){if(active){frees++;freed_address=(uintptr_t)b;assert(freed_address==allocated_address);}__real_netBufferFree(b);}
error_t __real_netBufferSetLength(NetBuffer*,size_t);
error_t __wrap_netBufferSetLength(NetBuffer*b,size_t n){if(active)sets++;error_t e=__real_netBufferSetLength(b,n);if(active)set_result=e;return e;}
error_t __real_udpSendBuffer(NetContext*,NetInterface*,const IpAddr*,uint16_t,const IpAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*);
error_t __wrap_udpSendBuffer(NetContext*n,NetInterface*i,const IpAddr*s,uint16_t sp,const IpAddr*d,uint16_t dp,NetBuffer*b,size_t o,NetTxAncillary*a){if(active){assert(udps<2&&n==i->netContext&&s==NULL&&sp==MDNS_PORT&&dp==MDNS_PORT&&a->ttl==255);udps++;}error_t e=__real_udpSendBuffer(n,i,s,sp,d,dp,b,o,a);if(active)udp_results[udps-1]=e;return e;}
error_t __wrap_ipSendDatagram(NetInterface*i,const IpPseudoHeader*p,NetBuffer*b,size_t o,NetTxAncillary*a){(void)i;(void)p;(void)b;(void)o;(void)a;fputs("EXCLUDED_IP_DATAGRAM\n",stderr);abort();}
void __real_netLock(NetContext*);
void __wrap_netLock(NetContext*n){if(active)locks++;__real_netLock(n);}
void __real_netUnlock(NetContext*);
void __wrap_netUnlock(NetContext*n){if(active)unlocks++;__real_netUnlock(n);}
void __real_osAcquireMutex(OsMutex*);
void __wrap_osAcquireMutex(OsMutex*m){if(active)acquires++;__real_osAcquireMutex(m);}
void __real_osReleaseMutex(OsMutex*);
void __wrap_osReleaseMutex(OsMutex*m){if(active)releases++;__real_osReleaseMutex(m);}
#define MATCH(fn) _Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__real_ ## fn)),"real " #fn);_Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__wrap_ ## fn)),"wrap " #fn)
MATCH(osGetSystemTime);MATCH(dnsSdResponderChangeState);MATCH(dnsSdResponderChangeInstanceName);MATCH(dnsSdResponderSendProbe);MATCH(dnsSdResponderSendAnnouncement);MATCH(mdnsCreateMessage);MATCH(mdnsSendMessage);MATCH(mdnsDeleteMessage);MATCH(netBufferFree);MATCH(netBufferSetLength);MATCH(udpSendBuffer);MATCH(netLock);MATCH(netUnlock);MATCH(osAcquireMutex);MATCH(osReleaseMutex);
_Static_assert(__builtin_types_compatible_p(__typeof__(&ipSendDatagram),__typeof__(&__wrap_ipSendDatagram)),"excluded IP type");
static void setup(DnsSdResponderService*s,DnsSdResponderContext*c,MdnsResponderContext*m,NetInterface*i,NetContext*n,systime_t now)
{
 memset(s,0,2*sizeof(*s));memset(c,0,sizeof(*c));memset(m,0,sizeof(*m));memset(i,0,sizeof(*i));memset(n,0,sizeof(*n));n->interfaces=i;n->numInterfaces=1;i->netContext=n;i->linkState=FALSE;i->mdnsResponderContext=m;m->interface=i;m->state=MDNS_STATE_IDLE;strcpy(m->hostname,"node");c->interface=i;c->netContext=n;c->services=s;c->numServices=1;c->numAnnouncements=2;c->ttl=120;original_interface=i;systemTicks=now;
 for(unsigned k=0;k<2;k++){s[k].context=c;s[k].state=MDNS_STATE_WAITING;strcpy(s[k].instanceName,"Node");strcpy(s[k].serviceName,"_test._tcp");s[k].port=80;s[k].metadataLen=1;s[k].metadata[0]=0;s[k].timestamp=now;}
 reset();
}
static void network_done(unsigned sent)
{
 if(sent){assert(creates==1&&sends==1&&deletes==1&&frees==1&&sets==1&&udps==2);assert(create_result==NO_ERROR&&send_result==NO_ERROR&&set_result==NO_ERROR&&udp_results[0]!=NO_ERROR&&udp_results[1]!=NO_ERROR);assert(allocated_address==freed_address);}
 else assert(!creates&&!sends&&!deletes&&!frees&&!sets&&!udps);
}
static void matrix(void)
{
 const systime_t times[]={0,UINT32_MAX,0x80000000U};
 for(unsigned ti=0;ti<3;ti++)for(unsigned k=0;k<23;k++){
  DnsSdResponderService s[2],before[2];DnsSdResponderContext c,cb;MdnsResponderContext m;NetInterface i;NetContext n;systime_t now=times[ti];setup(s,&c,&m,&i,&n,now);unsigned change=0,send=0,rename=0;MdnsState state=MDNS_STATE_WAITING;uint_t count=0;systime_t timeout=0;
  switch(k){
  case 0:s[0].instanceName[0]=0;break;
  case 1:s[0].serviceName[0]=0;break;
  case 2:s[0].state=(MdnsState)99;state=(MdnsState)99;break;
  case 3:break;
  case 4:s[0].state=state=MDNS_STATE_INIT;break;
  case 5:s[0].state=state=MDNS_STATE_INIT;c.running=TRUE;i.mdnsResponderContext=NULL;break;
  case 6:s[0].state=state=MDNS_STATE_INIT;c.running=TRUE;m.state=MDNS_STATE_WAITING;break;
  case 7:s[0].state=MDNS_STATE_INIT;c.running=TRUE;state=MDNS_STATE_PROBING;change=1;break;
  case 8:s[0].state=state=MDNS_STATE_IDLE;break;
  case 9:s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;state=MDNS_STATE_PROBING;change=1;break;
  case 10:s[0].state=MDNS_STATE_PROBING;s[0].conflict=TRUE;s[0].retransmitCount=1;state=MDNS_STATE_PROBING;change=rename=1;timeout=MDNS_PROBE_CONFLICT_DELAY;break;
  case 11:s[0].state=MDNS_STATE_PROBING;s[0].tieBreakLost=TRUE;s[0].retransmitCount=1;state=MDNS_STATE_PROBING;change=1;timeout=MDNS_PROBE_DEFER_DELAY;break;
  case 12:s[0].state=state=MDNS_STATE_PROBING;send=1;count=1;timeout=MDNS_PROBE_DELAY;break;
  case 13:s[0].state=state=MDNS_STATE_PROBING;s[0].retransmitCount=1;send=1;count=2;timeout=MDNS_PROBE_DELAY;break;
  case 14:s[0].state=state=MDNS_STATE_PROBING;s[0].timeout=timeout=100;break;
  case 15:s[0].state=MDNS_STATE_PROBING;s[0].retransmitCount=MDNS_PROBE_NUM;state=MDNS_STATE_ANNOUNCING;change=1;break;
  case 16:s[0].state=MDNS_STATE_PROBING;s[0].retransmitCount=MDNS_PROBE_NUM;c.numAnnouncements=0;state=MDNS_STATE_IDLE;change=1;break;
  case 17:s[0].state=MDNS_STATE_ANNOUNCING;s[0].conflict=TRUE;state=MDNS_STATE_PROBING;change=1;break;
  case 18:s[0].state=state=MDNS_STATE_ANNOUNCING;send=2;count=1;timeout=MDNS_ANNOUNCE_DELAY;break;
  case 19:s[0].state=MDNS_STATE_ANNOUNCING;s[0].retransmitCount=1;send=2;change=1;state=MDNS_STATE_IDLE;break;
  case 20:s[0].state=state=MDNS_STATE_ANNOUNCING;s[0].retransmitCount=2;c.numAnnouncements=4;s[0].timeout=20;s[0].timestamp=now-20;send=2;count=3;timeout=40;break;
  case 21:s[0].state=state=MDNS_STATE_ANNOUNCING;s[0].retransmitCount=UINT32_MAX;s[0].timeout=0x80000000U;s[0].timestamp=now-0x80000000U;send=2;count=0;timeout=0;break;
  case 22:s[0].state=state=MDNS_STATE_PROBING;s[0].conflict=s[0].tieBreakLost=TRUE;send=1;count=1;timeout=MDNS_PROBE_DELAY;break;
  }
  memcpy(before,s,sizeof(s));memcpy(&cb,&c,sizeof(c));dnsSdResponderTick(&c);assert(s[0].state==state&&s[0].retransmitCount==count);assert(changes==change&&renames==rename&&probes==(send==1)&&announces==(send==2)&&clocks==1+change);assert(samples[0]==now&&s[0].timestamp==now);if(k==7)assert(s[0].timeout<=MDNS_RAND_DELAY_MAX);else assert(s[0].timeout==timeout);if(rename)assert(!strcmp(s[0].instanceName,"Node (2)"));if(k==22)assert(!s[0].conflict&&!s[0].tieBreakLost);assert(!memcmp(&c,&cb,sizeof(c))&&!memcmp(&s[1],&before[1],sizeof(s[1])));assert(!locks&&!unlocks&&!callbacks);network_done(send!=0);if(send)assert((send==1?probe_result:announce_result)==NO_ERROR);if(!send&&!change)assert(!memcmp(s,before,sizeof(s)));active=0;positive++;matrix_count++;
 }
}
static void mutate(DnsSdResponderService*s,NetInterface*i,MdnsState state)
{
 (void)state;callbacks++;
 if(callback_mode==1){s->context->numServices=0;systemTicks+=7;}
 if(callback_mode==2){s->context->services=alternate;s->context->interface=NULL;}
 if(callback_mode==3){assert(i==(callbacks==1?original_interface:NULL));s->context->interface=NULL;}
 if(callback_mode==4){systemTicks+=7;}
 if(callback_mode==5){free(s->context);}
 if(callback_mode==6){s->context->numServices=2;}
}
static void callback_cases(void)
{
 for(unsigned k=1;k<=4;k++){
  DnsSdResponderService s[2];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,100);callback_mode=k;c.numServices=2;c.stateChangeEvent=mutate;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;
  if(k==1)memset(&s[1],0xa5,sizeof(s[1]));
  if(k==2){memset(alternate,0xa5,sizeof(alternate));alternate[1].instanceName[0]=0;memset(&s[1],0xa5,sizeof(s[1]));}
  if(k==3){c.running=TRUE;s[1].state=MDNS_STATE_INIT;}
  if(k==4){s[1].state=MDNS_STATE_IDLE;s[1].conflict=TRUE;}
  dnsSdResponderTick(&c);assert(callbacks==(k<3?1:2)&&changes==callbacks&&clocks==callbacks+1&&locks==callbacks&&unlocks==callbacks&&acquires==callbacks&&releases==callbacks);assert(s[0].timestamp==100&&samples[0]==100&&samples[1]==100);if(k==1)assert(c.numServices==0);if(k==2)assert(c.services==alternate&&c.interface==NULL);if(k==3)assert(s[1].state==MDNS_STATE_PROBING&&c.interface==NULL);if(k==4)assert(s[1].timestamp==107&&samples[2]==107&&systemTicks==114);network_done(0);active=0;positive++;callback_count++;
 }
}
static void readonly_cases(void)
{
 long page=sysconf(_SC_PAGESIZE);assert(page>0&&(size_t)page>sizeof(DnsSdResponderService)&&(size_t)page>sizeof(DnsSdResponderContext));
 for(unsigned k=0;k<2;k++){
  DnsSdResponderService*s=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);DnsSdResponderContext*c=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(s!=MAP_FAILED&&c!=MAP_FAILED);memset(s,0xa5,sizeof(*s));memset(c,0xa5,sizeof(*c));c->interface=NULL;c->numServices=1;c->services=s;s->instanceName[0]=0;if(k){s->instanceName[0]='A';s->serviceName[0]='B';s->state=(MdnsState)99;}assert(mprotect(s,(size_t)page,PROT_READ)==0&&mprotect(c,(size_t)page,PROT_READ)==0);reset();dnsSdResponderTick(c);assert(clocks==1&&!changes&&!probes&&!announces);network_done(0);active=0;assert(munmap(s,(size_t)page)==0&&munmap(c,(size_t)page)==0);positive++;readonly_count++;
 }
}
static void errors(void)
{
 for(unsigned k=0;k<2;k++){
  DnsSdResponderService s[2];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,500);strcpy(s[0].serviceName,".");s[0].state=k?MDNS_STATE_ANNOUNCING:MDNS_STATE_PROBING;dnsSdResponderTick(&c);assert((k?announce_result:probe_result)==ERROR_INVALID_NAME&&s[0].retransmitCount==1&&s[0].timestamp==500&&s[0].timeout==(k?MDNS_ANNOUNCE_DELAY:MDNS_PROBE_DELAY));assert(creates==1&&deletes==1&&frees==1&&!sends&&!udps&&allocated_address==freed_address);active=0;positive++;error_count++;
 }
}
static MdnsMessage retained[32768];
static void limited(unsigned announce)
{
 struct rlimit lim={33554432,33554432};assert(setrlimit(RLIMIT_AS,&lim)==0);unsigned count=0;for(;count<32768;count++)if(mdnsCreateMessage(&retained[count],FALSE)!=NO_ERROR)break;assert(count>0&&count<32768);DnsSdResponderService s[2];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,500);s[0].state=announce?MDNS_STATE_ANNOUNCING:MDNS_STATE_PROBING;dnsSdResponderTick(&c);assert(create_result==ERROR_OUT_OF_RESOURCES&&(announce?announce_result:probe_result)==ERROR_OUT_OF_RESOURCES&&creates==1&&!deletes&&!frees&&!sends&&!udps&&s[0].retransmitCount==1&&s[0].timestamp==500);active=0;for(unsigned k=0;k<count;k++)mdnsDeleteMessage(&retained[k]);printf("LIMIT=33554432 RETAINED=%u PROBE=%u ANNOUNCE=%u IGNORED_OUT_OF_RESOURCES=1\n",count,!announce,announce);
}
int main(int argc,char**argv)
{
 setvbuf(stdout,NULL,_IONBF,0);assert(argc==2);unsigned mode=(unsigned)strtoul(argv[1],NULL,10);if(mode>=100){assert(mode<=101);limited(mode-100);return 0;}
 if(mode==0){matrix();callback_cases();readonly_cases();errors();reset();dnsSdResponderTick(NULL);assert(!clocks);active=0;positive++;early_count++;DnsSdResponderContext empty;memset(&empty,0xa5,sizeof(empty));empty.interface=NULL;empty.numServices=0;reset();dnsSdResponderTick(&empty);assert(clocks==1);active=0;positive++;early_count++;printf("POSITIVE=%u MATRIX=%u CALLBACK=%u READONLY=%u ERROR_PATH=%u EARLY=%u\n",positive,matrix_count,callback_count,readonly_count,error_count,early_count);return 0;}
 DnsSdResponderService s[2];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,500);
 if(mode==1){c.interface=NULL;c.running=TRUE;s[0].state=MDNS_STATE_INIT;dnsSdResponderTick(&c);}
 if(mode==2){void*p=malloc(1);assert(p);dnsSdResponderTick(p);}
 if(mode==3){void*p=malloc(1);assert(p);c.services=p;dnsSdResponderTick(&c);}
 if(mode==4){long page=sysconf(_SC_PAGESIZE);DnsSdResponderService*p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);*p=s[0];p->state=MDNS_STATE_IDLE;p->conflict=TRUE;c.services=p;assert(mprotect(p,(size_t)page,PROT_READ)==0);dnsSdResponderTick(&c);}
 if(mode==5){s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;s[0].context=NULL;dnsSdResponderTick(&c);}
 if(mode==6){DnsSdResponderContext*p=malloc(sizeof(c));assert(p);*p=c;s[0].context=p;p->stateChangeEvent=mutate;callback_mode=5;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(p);}
 if(mode==7){DnsSdResponderService*p=malloc(sizeof(s[0]));assert(p);*p=s[0];c.services=p;c.stateChangeEvent=mutate;callback_mode=6;p->state=MDNS_STATE_IDLE;p->conflict=TRUE;dnsSdResponderTick(&c);}
 if(mode==8){i.linkState=TRUE;i.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;i.ipv4Context.addrList[0].addr=IPV4_ADDR(192,0,2,1);i.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,255,255,0);s[0].state=MDNS_STATE_PROBING;dnsSdResponderTick(&c);}
 if(mode==9)__wrap_ipSendDatagram(NULL,NULL,NULL,0,NULL);
 if(mode==10){strcpy(s[0].serviceName,".");s[0].state=MDNS_STATE_PROBING;dnsSdResponderTick(&c);fputs("FALSE_ERROR_PREVENTS_PROGRESS\n",stderr);assert(s[0].retransmitCount==0);}
 if(mode==11){callback_mode=1;c.numServices=2;c.stateChangeEvent=mutate;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);fputs("FALSE_COUNT_SNAPSHOT\n",stderr);assert(c.numServices==2);}
 if(mode==12){callback_mode=4;c.numServices=2;c.stateChangeEvent=mutate;s[0].state=s[1].state=MDNS_STATE_IDLE;s[0].conflict=s[1].conflict=TRUE;dnsSdResponderTick(&c);fputs("FALSE_EQUAL_CLOCK_SAMPLES\n",stderr);assert(s[0].timestamp==s[1].timestamp);}
 if(mode==13){DnsSdResponderContext*p=malloc(sizeof(c));assert(p);*p=c;volatile uintptr_t dead=(uintptr_t)p;free(p);dnsSdResponderTick((DnsSdResponderContext*)dead);}
 fputs("CONTROL_RETURNED\n",stderr);return 99;
}
