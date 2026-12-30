#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_responder_misc.h"
#define PREFIX NetInterface ni;DnsSdResponderContext c;DnsQuestion q;UdpHeader u;MdnsMessage m;ni.dnsSdResponderContext=&c;c.ttl=120;c.numServices=0;q.qclass=HTONS(DNS_RR_CLASS_IN);q.qtype=HTONS(DNS_RR_TYPE_PTR);m.udpHeader=&u;u.srcPort=HTONS(MDNS_PORT);(void)&m;(void)&q;(void)&u
#define ONE PREFIX;DnsSdResponderService s;c.numServices=1;c.services=&s
#define NAMED ONE;s.instanceName[0]='A';s.serviceName[0]='B'
#define CALL dnsSdResponderParseQuestion(&ni,&m,12,&q,NULL)
#define ACTIVE NetContext n={0};NetInterface ni={0};MdnsResponderContext mr={0};DnsSdResponderContext c={0};DnsSdResponderService s={0};DnsQuestion q={0};UdpHeader u={0};MdnsMessage m={0},r={0};union {DnsHeader header;uint8_t bytes[MDNS_MESSAGE_MAX_SIZE];} out={0};uint8_t input[128]={0};ni.netContext=&n;ni.mdnsResponderContext=&mr;ni.dnsSdResponderContext=&c;mr.interface=&ni;mr.hostname[0]='h';c.netContext=&n;c.interface=&ni;c.services=&s;c.numServices=1;c.ttl=120;s.context=&c;s.state=MDNS_STATE_IDLE;s.instanceName[0]='A';s.serviceName[0]='B';s.port=80;s.metadata[0]=1;s.metadata[1]='x';s.metadataLen=2;m.udpHeader=&u;u.srcPort=HTONS(MDNS_PORT);q.qclass=HTONS(DNS_RR_CLASS_IN);q.qtype=HTONS(DNS_RR_TYPE_PTR);m.dnsHeader=(DnsHeader *)input;r.dnsHeader=&out.header;r.length=sizeof(DnsHeader)
#define RUN dnsSdResponderParseQuestion(&ni,&m,12,&q,&r)
error_t absentQuestion(void){NetInterface ni;ni.dnsSdResponderContext=NULL;return dnsSdResponderParseQuestion(&ni,NULL,SIZE_MAX,NULL,NULL);}
error_t emptyQuestion(void){PREFIX;return CALL;}
error_t emptyLegacy(void){PREFIX;u.srcPort=HTONS(1);return CALL;}
error_t firstEmpty(void){ONE;s.instanceName[0]=0;return CALL;}
error_t secondEmpty(void){ONE;s.instanceName[0]='A';s.serviceName[0]=0;return CALL;}
error_t initQuestion(void){NAMED;s.state=MDNS_STATE_INIT;return CALL;}
error_t waitingQuestion(void){NAMED;s.state=MDNS_STATE_WAITING;return CALL;}
error_t probingQuestion(void){NAMED;s.state=MDNS_STATE_PROBING;return CALL;}
error_t rejectedClass(void){NAMED;s.state=MDNS_STATE_IDLE;q.qclass=HTONS(2);return CALL;}
error_t rejectedQuClass(void){NAMED;s.state=(MdnsState)99;q.qclass=HTONS(2|MDNS_QCLASS_QU);return CALL;}
error_t zeroLengthName(void){NAMED;s.state=MDNS_STATE_IDLE;m.dnsHeader=NULL;m.length=0;return CALL;}
error_t beforeHeaderName(void){NAMED;s.state=(MdnsState)99;m.dnsHeader=NULL;m.length=12;return dnsSdResponderParseQuestion(&ni,&m,0,&q,NULL);}
error_t afterLengthName(void){NAMED;s.state=MDNS_STATE_IDLE;m.dnsHeader=NULL;m.length=12;return dnsSdResponderParseQuestion(&ni,&m,SIZE_MAX,&q,NULL);}
error_t enumQuestion(void){ACTIVE;const uint8_t name[]={9,'_','s','e','r','v','i','c','e','s',7,'_','d','n','s','-','s','d',4,'_','u','d','p',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);return RUN;}
error_t typeQuestion(void){ACTIVE;const uint8_t name[]={1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);return RUN;}
error_t instanceSrv(void){ACTIVE;const uint8_t name[]={1,'A',1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);q.qtype=HTONS(DNS_RR_TYPE_SRV);return RUN;}
error_t instanceTxt(void){ACTIVE;const uint8_t name[]={1,'A',1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);q.qtype=HTONS(DNS_RR_TYPE_TXT);return RUN;}
error_t instanceAny(void){ACTIVE;const uint8_t name[]={1,'A',1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);q.qtype=HTONS(DNS_RR_TYPE_ANY);q.qclass=HTONS(DNS_RR_CLASS_ANY|MDNS_QCLASS_QU);return RUN;}
error_t instanceOtherLegacy(void){ACTIVE;const uint8_t name[]={1,'A',1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);q.qtype=HTONS(DNS_RR_TYPE_A);u.srcPort=HTONS(1);return RUN;}
error_t sharedWrap(void){ACTIVE;const uint8_t name[]={1,'B',5,'l','o','c','a','l',0};osMemcpy(input+12,name,sizeof(name));m.length=12+sizeof(name);r.sharedRecordCount=~(uint_t)0;error_t e=RUN;/*@ assert e==0 ==> r.sharedRecordCount==0; */return e;}
void ordinaryNoResponder(void){NetInterface ni;ni.mdnsResponderContext=NULL;mdnsResponderProcessQuery(&ni,NULL);}
void ordinaryEmptyPacket(void){NetContext n={0};NetInterface ni={0};MdnsResponderContext mr={0};DnsSdResponderContext c={0};DnsHeader h={0};UdpHeader u={0};IpPseudoHeader p={0};MdnsMessage m={0};ni.netContext=&n;ni.mdnsResponderContext=&mr;ni.dnsSdResponderContext=&c;mr.interface=&ni;c.interface=&ni;p.length=sizeof(Ipv4PseudoHeader);p.ipv4Data.destAddr=MDNS_IPV4_MULTICAST_ADDR;u.srcPort=HTONS(MDNS_PORT);m.pseudoHeader=&p;m.udpHeader=&u;m.dnsHeader=&h;m.length=sizeof(h);mdnsResponderProcessQuery(&ni,&m);mdnsDeleteMessage(&mr.ipv4Response);}
error_t missingInterface(void){return dnsSdResponderParseQuestion(NULL,NULL,0,NULL,NULL);}
error_t missingContextPointer(void){NetInterface ni;return dnsSdResponderParseQuestion(&ni,NULL,0,NULL,NULL);}
error_t missingCount(void){NetInterface ni;DnsSdResponderContext c;DnsQuestion q;UdpHeader u;MdnsMessage m;ni.dnsSdResponderContext=&c;c.ttl=120;q.qclass=HTONS(1);q.qtype=HTONS(12);m.udpHeader=&u;u.srcPort=HTONS(MDNS_PORT);return CALL;}
error_t missingQclass(void){PREFIX;DnsQuestion bad;bad.qtype=q.qtype;return dnsSdResponderParseQuestion(&ni,&m,12,&bad,NULL);}
error_t missingQtype(void){PREFIX;DnsQuestion bad;bad.qclass=q.qclass;return dnsSdResponderParseQuestion(&ni,&m,12,&bad,NULL);}
error_t missingTtl(void){PREFIX;DnsSdResponderContext bad;bad.numServices=0;ni.dnsSdResponderContext=&bad;return CALL;}
error_t missingUdpPointer(void){PREFIX;MdnsMessage bad;return dnsSdResponderParseQuestion(&ni,&bad,12,&q,NULL);}
error_t missingSourcePort(void){PREFIX;UdpHeader bad;m.udpHeader=&bad;return CALL;}
error_t missingList(void){PREFIX;c.numServices=1;return CALL;}
error_t missingFirst(void){ONE;return CALL;}
error_t missingSecond(void){ONE;s.instanceName[0]='A';return CALL;}
error_t missingState(void){NAMED;return CALL;}
error_t rejectedMissingState(void){NAMED;q.qclass=HTONS(2);return CALL;}
error_t nullServices(void){PREFIX;c.numServices=1;c.services=NULL;return CALL;}
error_t falseAbsent(void){NetInterface ni;ni.dnsSdResponderContext=NULL;error_t e=dnsSdResponderParseQuestion(&ni,NULL,0,NULL,NULL);/*@ assert negative_post: e!=0; */return e;}
error_t falseEmpty(void){PREFIX;error_t e=CALL;/*@ assert negative_post: e!=0; */return e;}
error_t falseQuiet(void){NAMED;s.state=MDNS_STATE_PROBING;error_t e=CALL;/*@ assert negative_post: e!=0; */return e;}
error_t falseZeroLength(void){NAMED;s.state=MDNS_STATE_IDLE;m.dnsHeader=NULL;m.length=0;error_t e=CALL;/*@ assert negative_post: e!=0; */return e;}
