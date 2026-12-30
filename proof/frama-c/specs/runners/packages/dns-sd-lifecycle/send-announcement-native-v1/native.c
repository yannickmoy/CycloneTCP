#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "core/ip.h"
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
#ifdef NDEBUG
#error Assertions required
#endif
_Static_assert(DNS_SD_RESPONDER_SUPPORT==ENABLED && MDNS_RESPONDER_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED,"profile");
_Static_assert(DNS_SD_MAX_INSTANCE_NAME_LEN==32 && DNS_SD_MAX_SERVICE_NAME_LEN==32 && DNS_SD_MAX_METADATA_LEN==128,"bounds");
static unsigned active,creates,sends,deletes,frees,sets,udps,positives,records,errors;
static uintptr_t allocated_address,freed_address;
static int expected_partial_answers;
static error_t create_result,send_result,set_result,udp_results[2];
static const DnsSdResponderService *tracked;
static char events[32];static unsigned event_count;
static uint8_t before_send[MDNS_MESSAGE_MAX_SIZE];static size_t packet_length;
static void event(char e){if(active){assert(event_count+1<sizeof(events));events[event_count++]=e;events[event_count]=0;}}
static unsigned be16(const uint8_t*p){return ((unsigned)p[0]<<8)|p[1];}
static uint32_t be32(const uint8_t*p){return ((uint32_t)p[0]<<24)|((uint32_t)p[1]<<16)|((uint32_t)p[2]<<8)|p[3];}
/* Independent bounded label oracle, only for valid finite names. */
static void component(uint8_t*out,size_t*off,const char*s){while(*s){const char*d=strchr(s,'.');size_t n=d?(size_t)(d-s):strlen(s);assert(n>0&&n<=63);out[(*off)++]=(uint8_t)n;memcpy(out+*off,s,n);*off+=n;if(!d)break;s=d+1;}}
static size_t owner(uint8_t*out,const char*a,const char*b){size_t n=0;component(out,&n,a);component(out,&n,b);component(out,&n,"local");out[n++]=0;return n;}
static void packet(const MdnsMessage*m)
{
 const uint8_t*p=(const uint8_t*)m->dnsHeader;
 uint8_t name[256],host[128],service[128],enumeration[128];
 size_t nn=owner(name,tracked->instanceName,tracked->serviceName);
 size_t hn=owner(host,"",tracked->context->interface->mdnsResponderContext->hostname);
 size_t sn=owner(service,"",tracked->serviceName),en=owner(enumeration,"","_services._dns-sd._udp");
 assert(m->length>=12&&m->length<=sizeof(before_send));packet_length=m->length;
 assert(m->dnsHeader->id==0&&m->dnsHeader->qr==1&&m->dnsHeader->aa==1&&m->dnsHeader->opcode==0&&m->dnsHeader->tc==0&&m->dnsHeader->rd==0&&m->dnsHeader->ra==0&&m->dnsHeader->z==0&&m->dnsHeader->rcode==0);
 assert(m->dnsHeader->qdcount==0&&m->dnsHeader->ancount==4&&m->dnsHeader->nscount==0&&m->dnsHeader->arcount==0&&m->sharedRecordCount==0);
 size_t off=12;
 assert(!memcmp(p+off,enumeration,en));off+=en;
 assert(be16(p+off)==DNS_RR_TYPE_PTR&&be16(p+off+2)==DNS_RR_CLASS_IN&&be32(p+off+4)==DNS_SD_DEFAULT_RR_TTL&&be16(p+off+8)==sn);off+=10;
 assert(!memcmp(p+off,service,sn));off+=sn;
 assert(!memcmp(p+off,service,sn));off+=sn;
 assert(be16(p+off)==DNS_RR_TYPE_PTR&&be16(p+off+2)==DNS_RR_CLASS_IN&&be32(p+off+4)==DNS_SD_DEFAULT_RR_TTL&&be16(p+off+8)==nn);off+=10;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(be16(p+off)==DNS_RR_TYPE_SRV&&be16(p+off+2)==(MDNS_RCLASS_CACHE_FLUSH|DNS_RR_CLASS_IN)&&be32(p+off+4)==DNS_SD_DEFAULT_RR_TTL&&be16(p+off+8)==6+hn);off+=10;
 assert(be16(p+off)==tracked->priority&&be16(p+off+2)==tracked->weight&&be16(p+off+4)==tracked->port);off+=6;
 assert(!memcmp(p+off,host,hn));off+=hn;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(be16(p+off)==DNS_RR_TYPE_TXT&&be16(p+off+2)==(MDNS_RCLASS_CACHE_FLUSH|DNS_RR_CLASS_IN)&&be32(p+off+4)==DNS_SD_DEFAULT_RR_TTL&&be16(p+off+8)==tracked->metadataLen);off+=10;
 assert(!memcmp(p+off,tracked->metadata,tracked->metadataLen));off+=tracked->metadataLen;
 assert(off==m->length);records+=4;memcpy(before_send,p,packet_length);
}
error_t __real_mdnsCreateMessage(MdnsMessage*,bool_t);
error_t __wrap_mdnsCreateMessage(MdnsMessage*m,bool_t q){event('C');if(active){creates++;assert(q==TRUE);}error_t e=__real_mdnsCreateMessage(m,q);if(active){create_result=e;if(!e)allocated_address=(uintptr_t)m->buffer;}return e;}
error_t __real_mdnsSendMessage(NetInterface*,const MdnsMessage*,const IpAddr*,uint_t);
error_t __wrap_mdnsSendMessage(NetInterface*i,const MdnsMessage*m,const IpAddr*d,uint_t port){event('S');if(active){sends++;assert(i==tracked->context->interface&&d==NULL&&port==MDNS_PORT);packet(m);}error_t e=__real_mdnsSendMessage(i,m,d,port);if(active)send_result=e;return e;}
void __real_mdnsDeleteMessage(MdnsMessage*);
void __wrap_mdnsDeleteMessage(MdnsMessage*m){event('D');if(active){deletes++;assert((uintptr_t)m->buffer==allocated_address);if(expected_partial_answers>=0){assert(!sends&&m->dnsHeader->ancount==(unsigned)expected_partial_answers&&m->dnsHeader->qdcount==0&&m->dnsHeader->nscount==0&&m->dnsHeader->arcount==0);assert(m->length>=sizeof(DnsHeader));}if(sends){const uint8_t*p=(const uint8_t*)m->dnsHeader;assert(m->length==packet_length&&be16(p+4)==0&&be16(p+6)==4&&be16(p+8)==0&&be16(p+10)==0);assert(!memcmp(p+12,before_send+12,packet_length-12));}}__real_mdnsDeleteMessage(m);if(active)assert(m->buffer==NULL&&m->length==0);}
void __real_netBufferFree(NetBuffer*);
void __wrap_netBufferFree(NetBuffer*b){event('F');if(active){frees++;freed_address=(uintptr_t)b;assert(freed_address==allocated_address);}__real_netBufferFree(b);}
error_t __real_netBufferSetLength(NetBuffer*,size_t);
error_t __wrap_netBufferSetLength(NetBuffer*b,size_t n){event('L');if(active){sets++;assert((uintptr_t)b==allocated_address);}error_t e=__real_netBufferSetLength(b,n);if(active)set_result=e;return e;}
error_t __real_udpSendBuffer(NetContext*,NetInterface*,const IpAddr*,uint16_t,const IpAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*);
error_t __wrap_udpSendBuffer(NetContext*n,NetInterface*i,const IpAddr*s,uint16_t sp,const IpAddr*d,uint16_t dp,NetBuffer*b,size_t o,NetTxAncillary*a){event('U');if(active){assert(udps<2&&n==i->netContext&&s==NULL&&sp==MDNS_PORT&&dp==MDNS_PORT&&a->ttl==255);assert(d->length==(udps?16:4));udps++;}error_t e=__real_udpSendBuffer(n,i,s,sp,d,dp,b,o,a);if(active)udp_results[udps-1]=e;return e;}
error_t __wrap_ipSendDatagram(NetInterface*i,const IpPseudoHeader*p,NetBuffer*b,size_t o,NetTxAncillary*a){(void)i;(void)p;(void)b;(void)o;(void)a;fputs("EXCLUDED_IP_DATAGRAM\n",stderr);abort();}
#define MATCH(fn) _Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__real_ ## fn)),"real " #fn);_Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__wrap_ ## fn)),"wrap " #fn)
MATCH(mdnsCreateMessage);MATCH(mdnsSendMessage);MATCH(mdnsDeleteMessage);MATCH(netBufferFree);MATCH(netBufferSetLength);MATCH(udpSendBuffer);
_Static_assert(__builtin_types_compatible_p(__typeof__(&ipSendDatagram),__typeof__(&__wrap_ipSendDatagram)),"IP boundary type");
static void setup(DnsSdResponderService*s,DnsSdResponderContext*c,MdnsResponderContext*m,NetInterface*i,NetContext*n){memset(s,0xa5,sizeof(*s));memset(c,0xa5,sizeof(*c));memset(m,0xa5,sizeof(*m));memset(i,0,sizeof(*i));memset(n,0,sizeof(*n));n->interfaces=i;n->numInterfaces=1;i->netContext=n;i->linkState=FALSE;i->mdnsResponderContext=m;c->interface=i;s->context=c;strcpy(s->instanceName,"Printer");strcpy(s->serviceName,"_ipp._tcp");strcpy(m->hostname,"node");s->priority=257;s->weight=513;s->port=0x1234;s->metadataLen=0;for(size_t k=0;k<sizeof(s->metadata);k++)s->metadata[k]=(uint8_t)k;}
static void begin(const DnsSdResponderService*s){tracked=s;active=1;expected_partial_answers=-1;creates=sends=deletes=frees=sets=udps=0;allocated_address=freed_address=0;event_count=0;events[0]=0;create_result=send_result=set_result=ERROR_FAILURE;}
static void good(error_t e){assert(e==NO_ERROR&&e==set_result&&e==send_result&&create_result==NO_ERROR);assert(creates==1&&sends==1&&deletes==1&&frees==1&&sets==1&&udps==2);assert(udp_results[0]!=NO_ERROR&&udp_results[1]!=NO_ERROR);assert(allocated_address==freed_address&&!strcmp(events,"CSLUUDF"));active=0;positives++;}
static void rejected(error_t e,error_t expected){assert(e==expected&&create_result==NO_ERROR);assert(creates==1&&!sends&&deletes==1&&frees==1&&!sets&&!udps&&allocated_address==freed_address&&!strcmp(events,"CDF"));active=0;errors++;positives++;}
static void matrix(void){for(unsigned a=0;a<3;a++)for(unsigned b=0;b<4;b++)for(unsigned t=0;t<2;t++)for(unsigned hn=0;hn<2;hn++){DnsSdResponderService s,before;DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(&s,&c,&m,&i,&n);if(a==1)s.instanceName[0]=0;if(a==2){memset(s.instanceName,'x',32);s.instanceName[32]=0;}if(b==1)s.serviceName[0]=0;if(b==2)strcpy(s.serviceName,"a.b");if(b==3){memset(s.serviceName,'y',32);s.serviceName[32]=0;}if(hn){memset(m.hostname,'n',32);m.hostname[32]=0;}s.metadataLen=t?128:0;memcpy(&before,&s,sizeof(s));begin(&s);good(dnsSdResponderSendAnnouncement(&s));assert(!memcmp(&s,&before,sizeof(s)));}}
static void invalids(void){static const char*bad[]={".","a.",".a","a..b"};for(unsigned part=0;part<3;part++)for(unsigned k=0;k<4;k++){DnsSdResponderService s;DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(&s,&c,&m,&i,&n);strcpy(part==0?s.instanceName:part==1?s.serviceName:m.hostname,bad[k]);begin(&s);expected_partial_answers=part==1?0:part==0?1:2;rejected(dnsSdResponderSendAnnouncement(&s),ERROR_INVALID_NAME);}DnsSdResponderService s;DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(&s,&c,&m,&i,&n);s.metadataLen=MDNS_MESSAGE_MAX_SIZE;begin(&s);expected_partial_answers=3;rejected(dnsSdResponderSendAnnouncement(&s),ERROR_MESSAGE_TOO_LONG);}
static void sparse(void){DnsSdResponderService s;DnsSdResponderContext c;NetInterface i;memset(&s,0xa5,sizeof(s));memset(&c,0xa5,sizeof(c));memset(&i,0xa5,sizeof(i));s.context=&c;c.interface=&i;i.mdnsResponderContext=NULL;s.serviceName[0]='.';s.serviceName[1]=0;begin(&s);expected_partial_answers=0;rejected(dnsSdResponderSendAnnouncement(&s),ERROR_INVALID_NAME);}
static MdnsMessage retained[32768];
static void limited(void){struct rlimit lim={33554432,33554432};assert(setrlimit(RLIMIT_AS,&lim)==0);unsigned n=0;for(;n<32768;n++)if(mdnsCreateMessage(&retained[n],FALSE)!=NO_ERROR)break;assert(n>0&&n<32768);DnsSdResponderService s;DnsSdResponderContext c;memset(&s,0xa5,sizeof(s));memset(&c,0xa5,sizeof(c));s.context=&c;c.interface=NULL;begin(&s);error_t e=dnsSdResponderSendAnnouncement(&s);assert(e==ERROR_OUT_OF_RESOURCES&&creates==1&&create_result==e&&!sends&&!deletes&&!frees&&!sets&&!udps);active=0;for(unsigned k=0;k<n;k++)mdnsDeleteMessage(&retained[k]);printf("LIMIT=33554432 RETAINED=%u SPARSE_PREFIX_FAILURE=1\n",n);}
int main(int argc,char**argv){setvbuf(stdout,NULL,_IONBF,0);assert(argc==2);unsigned mode=(unsigned)strtoul(argv[1],NULL,10);if(mode==100){limited();return 0;}if(mode==0){matrix();invalids();sparse();printf("POSITIVE=%u MATRIX=48 REJECTED=%u RECORDS=%u\n",positives,errors,records);return 0;}DnsSdResponderService s;DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(&s,&c,&m,&i,&n);begin(&s);
 if(mode==1)dnsSdResponderSendAnnouncement(NULL);
 if(mode==2){void*p=malloc(1);assert(p);dnsSdResponderSendAnnouncement(p);}
 if(mode==3){s.context=NULL;dnsSdResponderSendAnnouncement(&s);}
 if(mode==4){c.interface=NULL;dnsSdResponderSendAnnouncement(&s);}
 if(mode==5){i.linkState=TRUE;i.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;i.ipv4Context.addrList[0].addr=IPV4_ADDR(192,0,2,1);i.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,255,255,0);dnsSdResponderSendAnnouncement(&s);}
 if(mode==6)__wrap_ipSendDatagram(NULL,NULL,NULL,0,NULL);
 if(mode==7){error_t e=dnsSdResponderSendAnnouncement(&s);good(e);fputs("FALSE_RETURN_EQUALS_UDP_ERROR\n",stderr);assert(e==udp_results[0]);}
 if(mode==8){good(dnsSdResponderSendAnnouncement(&s));fputs("FALSE_ANSWER_COUNT\n",stderr);assert(be16(before_send+6)==0);}
 if(mode==9){strcpy(s.instanceName,".");expected_partial_answers=1;error_t e=dnsSdResponderSendAnnouncement(&s);rejected(e,ERROR_INVALID_NAME);fputs("FALSE_ENCODER_ZERO_ACCEPTED\n",stderr);assert(e==NO_ERROR);}
 if(mode==10){DnsSdResponderContext*p=malloc(sizeof(c));assert(p);*p=c;volatile uintptr_t dead=(uintptr_t)p;free(p);s.context=(DnsSdResponderContext*)dead;dnsSdResponderSendAnnouncement(&s);}
 fputs("CONTROL_RETURNED\n",stderr);return 99;
}
