#include "core/net.h"
#include "core/ip.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_responder_misc.h"
#include <string.h>
_Static_assert(sizeof(UdpHeader)==8,"byte-backed header extent");
typedef struct {NetInterface iface;NetContext net;DnsSdResponderContext dns;MdnsResponderContext mdns;DnsSdResponderService service[2];MdnsMessage query;uint8_t udp[8];IpPseudoHeader pseudo;uint8_t bytes[512];} Fixture;
static const uint8_t owner[]={4,'N','o','d','e',5,'_','t','e','s','t',4,'_','t','c','p',5,'l','o','c','a','l',0};
static const uint8_t txt[]={1,'x'};
static const uint8_t srv[]={0,1,0,2,0,80,4,'h','o','s','t',5,'l','o','c','a','l',0};
static void put16(uint8_t*p,unsigned n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void setup(Fixture*f){memset(f,0,sizeof(*f));f->iface.dnsSdResponderContext=&f->dns;f->iface.mdnsResponderContext=&f->mdns;f->iface.netContext=&f->net;f->net.interfaces=&f->iface;f->net.numInterfaces=1;f->dns.services=f->service;f->dns.numServices=1;f->dns.interface=&f->iface;f->dns.netContext=&f->net;f->mdns.interface=&f->iface;f->mdns.netContext=&f->net;memcpy(f->mdns.hostname,"host",5);memcpy(f->service[0].instanceName,"Node",5);memcpy(f->service[0].serviceName,"_test._tcp",11);f->service[0].priority=1;f->service[0].weight=2;f->service[0].port=80;f->service[0].metadataLen=2;memcpy(f->service[0].metadata,txt,2);f->service[0].tieBreakLost=7;f->query.dnsHeader=(DnsHeader*)f->bytes;f->query.length=12;f->query.udpHeader=(UdpHeader*)f->udp;((UdpHeader*)f->udp)->srcPort=HTONS(MDNS_PORT);f->query.pseudoHeader=&f->pseudo;f->pseudo.length=sizeof(Ipv4PseudoHeader);f->pseudo.ipv4Data.destAddr=MDNS_IPV4_MULTICAST_ADDR;}
static void add(Fixture*f,unsigned cls,unsigned type,const uint8_t*data,size_t len){size_t off=f->query.length;memcpy(f->bytes+off,owner,sizeof(owner));off+=sizeof(owner);put16(f->bytes+off,type);put16(f->bytes+off+2,cls);memset(f->bytes+off+4,0,4);put16(f->bytes+off+8,(unsigned)len);memcpy(f->bytes+off+10,data,len);f->query.length=off+10+len;f->query.dnsHeader->nscount=HTONS(NTOHS(f->query.dnsHeader->nscount)+1);}
static void invoke(Fixture*f){dnsSdResponderParseNsRecords(&f->iface,&f->query,12);}
void absentNs(void){NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderParseNsRecords(&i,NULL,SIZE_MAX);}
void emptyNs(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=0;dnsSdResponderParseNsRecords(&i,NULL,SIZE_MAX);}
void firstEmpty(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]=0;dnsSdResponderParseNsRecords(&i,NULL,SIZE_MAX);}
void secondEmpty(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';s.serviceName[0]=0;dnsSdResponderParseNsRecords(&i,NULL,SIZE_MAX);}
void noNs(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;MdnsMessage q;uint8_t bytes[12];i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';s.serviceName[0]='B';q.dnsHeader=(DnsHeader*)bytes;q.dnsHeader->nscount=0;dnsSdResponderParseNsRecords(&i,&q,SIZE_MAX);}
void badName(void){Fixture f;setup(&f);f.query.dnsHeader->nscount=HTONS(1);f.query.length=0;invoke(&f);}
void outOfRange(void){Fixture f;setup(&f);f.query.dnsHeader->nscount=HTONS(1);dnsSdResponderParseNsRecords(&f.iface,&f.query,SIZE_MAX);}
void truncatedName(void){Fixture f;setup(&f);f.bytes[12]=9;f.query.length=13;f.query.dnsHeader->nscount=HTONS(1);invoke(&f);}
void truncatedRecord(void){Fixture f;setup(&f);add(&f,1,16,txt,2);f.query.length=12+sizeof(owner)+9;invoke(&f);}
void truncatedData(void){Fixture f;setup(&f);add(&f,1,16,txt,2);f.query.length--;invoke(&f);}
void foreignOwner(void){Fixture f;setup(&f);add(&f,1,16,txt,2);f.bytes[13]='X';invoke(&f);}
void txtEqual(void){Fixture f;setup(&f);add(&f,1,16,txt,2);invoke(&f);}
void txtEarlier(void){Fixture f;setup(&f);uint8_t data[]={1,'w'};add(&f,1,16,data,2);invoke(&f);}
void txtLater(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};add(&f,1,16,data,2);invoke(&f);}
void typeEarlier(void){Fixture f;setup(&f);add(&f,1,1,txt,2);invoke(&f);}
void typeLater(void){Fixture f;setup(&f);add(&f,1,17,txt,2);invoke(&f);}
void classEarlier(void){Fixture f;setup(&f);add(&f,0,16,txt,2);invoke(&f);}
void classLater(void){Fixture f;setup(&f);add(&f,2,16,txt,2);invoke(&f);}
void equalPair(void){Fixture f;setup(&f);add(&f,1,16,txt,2);add(&f,1,33,srv,sizeof(srv));invoke(&f);}
void earlierSrv(void){Fixture f;setup(&f);uint8_t data[sizeof(srv)];memcpy(data,srv,sizeof(srv));data[1]=0;add(&f,1,16,txt,2);add(&f,1,33,data,sizeof(data));invoke(&f);}
void laterSrv(void){Fixture f;setup(&f);uint8_t data[sizeof(srv)];memcpy(data,srv,sizeof(srv));data[1]=2;add(&f,1,16,txt,2);add(&f,1,33,data,sizeof(data));invoke(&f);}
void shortSrv(void){Fixture f;setup(&f);add(&f,1,16,txt,2);add(&f,1,33,txt,0);invoke(&f);}
void extraRecord(void){Fixture f;setup(&f);add(&f,1,16,txt,2);add(&f,1,33,srv,sizeof(srv));add(&f,1,255,txt,2);invoke(&f);}
void duplicatesNs(void){Fixture f;setup(&f);add(&f,1,16,txt,2);add(&f,1,16,txt,2);invoke(&f);}
void reversePair(void){Fixture f;setup(&f);add(&f,1,33,srv,sizeof(srv));add(&f,1,16,txt,2);invoke(&f);}
void multipleNs(void){Fixture f;setup(&f);memcpy(&f.service[1],&f.service[0],sizeof(f.service[0]));f.dns.numServices=2;uint8_t data[]={1,'z'};add(&f,1,16,data,2);invoke(&f);}
void ordinaryNoResponder(void){NetInterface i;i.mdnsResponderContext=NULL;mdnsResponderProcessQuery(&i,NULL);}
void ordinaryEmptyAuthority(void){Fixture f;setup(&f);mdnsResponderProcessQuery(&f.iface,&f.query);}
void missingInterface(void){dnsSdResponderParseNsRecords(NULL,NULL,0);}
void missingContextPointer(void){NetInterface i;dnsSdResponderParseNsRecords(&i,NULL,0);}
void missingCount(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;dnsSdResponderParseNsRecords(&i,NULL,0);}
void missingList(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=1;dnsSdResponderParseNsRecords(&i,NULL,0);}
void missingFirst(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;dnsSdResponderParseNsRecords(&i,NULL,0);}
void missingSecond(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';dnsSdResponderParseNsRecords(&i,NULL,0);}
void missingQuery(void){Fixture f;setup(&f);dnsSdResponderParseNsRecords(&f.iface,NULL,0);}
void missingHeader(void){Fixture f;setup(&f);f.query.dnsHeader=NULL;invoke(&f);}
void missingNscount(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;MdnsMessage q;uint8_t bytes[12];i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';s.serviceName[0]='B';q.dnsHeader=(DnsHeader*)bytes;dnsSdResponderParseNsRecords(&i,&q,0);}
void missingLength(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;MdnsMessage q;uint8_t bytes[12];i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]='A';s.serviceName[0]='B';q.dnsHeader=(DnsHeader*)bytes;q.dnsHeader->nscount=HTONS(1);dnsSdResponderParseNsRecords(&i,&q,12);}
void missingMetadata(void){Fixture f;setup(&f);DnsSdResponderService s;memcpy(s.instanceName,"Node",5);memcpy(s.serviceName,"_test._tcp",11);f.dns.services=&s;add(&f,1,16,txt,2);invoke(&f);}
void missingMdnsPointer(void){Fixture f;setup(&f);NetInterface i;i.dnsSdResponderContext=&f.dns;add(&f,1,16,txt,2);add(&f,1,33,srv,sizeof(srv));dnsSdResponderParseNsRecords(&i,&f.query,12);}
void falseAbsent(void){NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderParseNsRecords(&i,NULL,0);/*@ assert negative_post: \false; */}
void falseEmpty(void){NetInterface i;DnsSdResponderContext c;i.dnsSdResponderContext=&c;c.numServices=0;dnsSdResponderParseNsRecords(&i,NULL,0);/*@ assert negative_post: \false; */}
void falseQuiet(void){NetInterface i;DnsSdResponderContext c;DnsSdResponderService s;i.dnsSdResponderContext=&c;c.numServices=1;c.services=&s;s.instanceName[0]=0;dnsSdResponderParseNsRecords(&i,NULL,0);/*@ assert negative_post: \false; */}
void falseNoRecords(void){Fixture f;setup(&f);invoke(&f);/*@ assert negative_post: \false; */}
void falseWin(void){Fixture f;setup(&f);uint8_t data[]={1,'z'};add(&f,1,16,data,2);invoke(&f);/*@ assert negative_post: f.service[0].tieBreakLost != 1; */}
