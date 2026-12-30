#include "core/net.h"
#include "core/ip.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"
#include <string.h>
_Static_assert(sizeof(UdpHeader)==8 && DNS_STATE_NONE==0 && MDNS_CLIENT_SUPPORT==ENABLED,"byte backing and client profile");
typedef struct {NetInterface iface;NetContext net;DnsSdResponderContext dns;MdnsResponderContext mdns;DnsSdResponderService service[2];MdnsMessage message;uint8_t udp[8];IpPseudoHeader pseudo;uint8_t bytes[512];} Fixture;
static const uint8_t owner[]={4,'N','o','d','e',5,'_','t','e','s','t',4,'_','t','c','p',5,'l','o','c','a','l',0};
static const uint8_t txt[]={1,'x'};
static const uint8_t srv[]={0,1,0,2,0,80,4,'h','o','s','t',5,'l','o','c','a','l',0};
static void put16(uint8_t*p,unsigned n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void setup(Fixture*f){memset(f,0,sizeof(*f));f->iface.dnsSdResponderContext=&f->dns;f->iface.mdnsResponderContext=&f->mdns;f->iface.netContext=&f->net;f->net.interfaces=&f->iface;f->net.numInterfaces=1;f->dns.services=f->service;f->dns.numServices=1;f->dns.interface=&f->iface;f->dns.netContext=&f->net;f->mdns.interface=&f->iface;f->mdns.netContext=&f->net;memcpy(f->mdns.hostname,"host",5);memcpy(f->service[0].instanceName,"Node",5);memcpy(f->service[0].serviceName,"_test._tcp",11);f->service[0].priority=1;f->service[0].weight=2;f->service[0].port=80;f->service[0].metadataLen=2;memcpy(f->service[0].metadata,txt,2);f->service[0].conflict=7;f->message.dnsHeader=(DnsHeader*)f->bytes;f->message.length=12;f->message.udpHeader=(UdpHeader*)f->udp;((UdpHeader*)f->udp)->srcPort=HTONS(MDNS_PORT);f->message.pseudoHeader=&f->pseudo;f->pseudo.length=sizeof(Ipv4PseudoHeader);f->pseudo.ipv4Data.destAddr=MDNS_IPV4_MULTICAST_ADDR;}
static DnsResourceRecord*packet(Fixture*f,unsigned cls,unsigned type,const uint8_t*data,size_t len){size_t off=12;memcpy(f->bytes+off,owner,sizeof(owner));off+=sizeof(owner);put16(f->bytes+off,type);put16(f->bytes+off+2,cls);memset(f->bytes+off+4,0,4);put16(f->bytes+off+8,(unsigned)len);memcpy(f->bytes+off+10,data,len);f->message.length=off+10+len;f->message.dnsHeader->ancount=HTONS(1);return(DnsResourceRecord*)(f->bytes+off);}
static void invoke(Fixture*f,const DnsResourceRecord*r){dnsSdResponderParseAnRecord(&f->iface,&f->message,12,r);}
void absentAn(void){NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void emptyAn(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=0;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void firstEmpty(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]=0;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void secondEmpty(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';s.serviceName[0]=0;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void badName(void){Fixture f;setup(&f);f.message.length=0;invoke(&f,NULL);}
void outOfRange(void){Fixture f;setup(&f);dnsSdResponderParseAnRecord(&f.iface,&f.message,SIZE_MAX,NULL);}
void truncatedName(void){Fixture f;setup(&f);f.bytes[12]=9;f.message.length=13;invoke(&f,NULL);}
void foreignNullRecord(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);f.bytes[13]='X';invoke(&f,NULL);}
void txtEqual(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,16,txt,2);invoke(&f,r);}
void wrongClass(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,2,16,txt,2);invoke(&f,r);}
void wrongType(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,255,txt,2);invoke(&f,r);}
void aType(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,1,txt,2);invoke(&f,r);}
void cacheFlushEqual(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,32769,16,txt,2);invoke(&f,r);}
void txtEarlier(void){Fixture f;setup(&f);uint8_t data[]={1,'w'};DnsResourceRecord*r=packet(&f,1,16,data,2);invoke(&f,r);}
void txtLater(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};DnsResourceRecord*r=packet(&f,1,16,data,2);invoke(&f,r);}
void flagPreserved(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,16,txt,2);invoke(&f,r);/*@ assert kept_flag: f.service[0].conflict == 7; */}
void noStateGate(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};f.service[0].state=MDNS_STATE_INIT;DnsResourceRecord*r=packet(&f,1,16,data,2);invoke(&f,r);/*@ assert conflict_set: f.service[0].conflict == 1; */}
void srvEqual(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,sizeof(srv));invoke(&f,r);}
void srvEarlier(void){Fixture f;setup(&f);uint8_t data[sizeof(srv)];memcpy(data,srv,sizeof(srv));data[1]=0;DnsResourceRecord*r=packet(&f,1,33,data,sizeof(data));invoke(&f,r);}
void srvLater(void){Fixture f;setup(&f);uint8_t data[sizeof(srv)];memcpy(data,srv,sizeof(srv));data[1]=2;DnsResourceRecord*r=packet(&f,1,33,data,sizeof(data));invoke(&f,r);}
void shortSrv0(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,0);invoke(&f,r);}
void shortSrv1(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,1);invoke(&f,r);}
void shortSrv2(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,2);invoke(&f,r);}
void shortSrv3(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,3);invoke(&f,r);}
void shortSrv4(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,4);invoke(&f,r);}
void shortSrv5(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,5);invoke(&f,r);}
void shortSrv6(void){Fixture f;setup(&f);DnsResourceRecord*r=packet(&f,1,33,srv,6);invoke(&f,r);}
void multipleAn(void){Fixture f;setup(&f);memcpy(&f.service[1],&f.service[0],sizeof(f.service[0]));f.dns.numServices=2;uint8_t data[]={1,'z'};DnsResourceRecord*r=packet(&f,1,16,data,2);invoke(&f,r);}
void sparseWrongClass(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);DnsResourceRecord r;r.rclass=HTONS(2);invoke(&f,&r);}
void sparseWrongType(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);DnsResourceRecord r;r.rclass=HTONS(1);r.rtype=HTONS(255);invoke(&f,&r);}
void ordinaryTxt(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};packet(&f,1,16,data,2);mdnsProcessResponse(&f.iface,&f.message);}
void ordinarySrv(void){Fixture f;setup(&f);uint8_t data[sizeof(srv)];memcpy(data,srv,sizeof(srv));data[1]=2;packet(&f,1,33,data,sizeof(data));mdnsProcessResponse(&f.iface,&f.message);}
void missingInterface(void){dnsSdResponderParseAnRecord(NULL,NULL,0,NULL);}
void missingContextPointer(void){NetInterface i;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void missingCount(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void missingList(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=1;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void missingFirst(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void missingSecond(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);}
void missingResponse(void){Fixture f;setup(&f);dnsSdResponderParseAnRecord(&f.iface,NULL,0,NULL);}
void missingHeader(void){Fixture f;setup(&f);f.message.dnsHeader=NULL;invoke(&f,NULL);}
void missingLength(void){Fixture f;setup(&f);MdnsMessage m;m.dnsHeader=f.message.dnsHeader;dnsSdResponderParseAnRecord(&f.iface,&m,12,NULL);}
void missingRecord(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);invoke(&f,NULL);}
void missingRclass(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);DnsResourceRecord r;invoke(&f,&r);}
void missingType(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);DnsResourceRecord r;r.rclass=HTONS(1);invoke(&f,&r);}
void missingMetadata(void){Fixture f;setup(&f);DnsSdResponderService s;memcpy(s.instanceName,"Node",5);memcpy(s.serviceName,"_test._tcp",11);f.dns.services=&s;DnsResourceRecord*r=packet(&f,1,16,txt,2);invoke(&f,r);}
void missingMdnsPointer(void){Fixture f;setup(&f);NetInterface i;i.dnsSdResponderContext=&f.dns;DnsResourceRecord*r=packet(&f,1,33,srv,sizeof(srv));dnsSdResponderParseAnRecord(&i,&f.message,12,r);}
void falseAbsent(void){NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);/*@ assert negative_post: \false; */}
void falseEmpty(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=0;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);/*@ assert negative_post: \false; */}
void falseQuiet(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]=0;dnsSdResponderParseAnRecord(&i,NULL,SIZE_MAX,NULL);/*@ assert negative_post: \false; */}
void falseForeign(void){Fixture f;setup(&f);packet(&f,1,16,txt,2);f.bytes[13]='X';invoke(&f,NULL);/*@ assert negative_post: \false; */}
void falseConflict(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};DnsResourceRecord*r=packet(&f,1,16,data,2);invoke(&f,r);/*@ assert negative_post: f.service[0].conflict != 1; */}
