#define _GNU_SOURCE
#include <unistd.h>
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <locale.h>
#include <sys/mman.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"
#define STORAGE 1240
static void be16(uint8_t *p,uint16_t v){p[0]=(uint8_t)(v>>8);p[1]=(uint8_t)v;}
static void be32(uint8_t *p,uint32_t v){p[0]=(uint8_t)(v>>24);p[1]=(uint8_t)(v>>16);p[2]=(uint8_t)(v>>8);p[3]=(uint8_t)v;}
static size_t part(const char *s,uint8_t *out)
{
 size_t n=0;if(!*s)return 0;
 while(*s){const char *e=strchr(s,'.');size_t k=e?(size_t)(e-s):strlen(s);assert(k>=1&&k<=63);out[n++]=(uint8_t)k;memcpy(out+n,s,k);n+=k;if(!e)break;s=e+1;}return n;
}
static size_t name(const char *instance,const char *service,uint8_t *out)
{
 size_t n=part(instance,out);n+=part(service,out+n);n+=part("local",out+n);out[n++]=0;return n;
}
static size_t decode(const uint8_t *p,size_t end,size_t pos,char *out,size_t cap)
{
 size_t k=0;assert(pos<end);
 while(p[pos]){unsigned n=p[pos++];assert(n<=63&&pos+n<=end);if(k){assert(k+1<cap);out[k++]='.';}assert(k+n<cap);memcpy(out+k,p+pos,n);k+=n;pos+=n;assert(pos<end);}
 out[k]=0;return pos+1;
}
static void setup(MdnsMessage *m,DnsSdResponderService *s,uint8_t *b,const char *instance,const char *service,size_t initial)
{
 memset(m,0xA5,sizeof(*m));memset(s,0xA5,sizeof(*s));memset(b,0xA5,STORAGE);memset(b,0,12);m->dnsHeader=(DnsHeader *)b;m->length=initial;strcpy(s->instanceName,instance);strcpy(s->serviceName,service);
}
static void valid_prefix(MdnsMessage *m,uint8_t *b,size_t length)
{
 assert(length>=23&&length<=1232);b[12]=0;be16(b+13,DNS_RR_TYPE_TXT);be16(b+15,DNS_RR_CLASS_IN);be32(b+17,10);be16(b+21,(uint16_t)(length-23));memset(b+23,0,length-23);m->dnsHeader->ancount=1;m->length=length;
}
static error_t expected(uint8_t *b,size_t *length,const char *instance,const char *service,uint32_t ttl,int duplicate)
{
 uint8_t target[128],owner[128];size_t payload=name("",service,target),own=name("","_services._dns-sd._udp",owner),o=*length;(void)instance;
 if(o+payload>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 memcpy(b+o,target,payload);
 if(duplicate)return NO_ERROR;
 if(o+own>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 memcpy(b+o,owner,own);o+=own;
 if(o+10>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 size_t rr=o;be16(b+rr,DNS_RR_TYPE_PTR);be16(b+rr+2,DNS_RR_CLASS_IN);be32(b+rr+4,ttl);o+=10;
 if(o+payload>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 memcpy(b+o,target,payload);be16(b+rr+8,(uint16_t)payload);
 uint16_t count;memcpy(&count,b+offsetof(DnsHeader,ancount),2);count++;memcpy(b+offsetof(DnsHeader,ancount),&count,2);*length=o+payload;return NO_ERROR;
}
static void matrix(void)
{
 const char *instances[]={"","a","a.b","abcdefgh"},*services[]={"","_x","_http._tcp"};const uint32_t ttls[]={0,40,UINT32_MAX};const size_t offsets[]={12,1182,1183,1192,1193,1202,1203,1232,1233};unsigned count=0;
 for(unsigned i=0;i<4;i++)for(unsigned j=0;j<3;j++)for(unsigned tt=0;tt<3;tt++)for(unsigned o=0;o<9;o++){
  uint8_t b[STORAGE],oracle[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,instances[i],services[j],offsets[o]);memcpy(oracle,b,STORAGE);size_t length=offsets[o];error_t e=expected(oracle,&length,instances[i],services[j],ttls[tt],0);error_t result=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,ttls[tt]);assert(result==e&&m.length==length&&memcmp(b,oracle,STORAGE)==0);count++;
 }
 assert(count==324);puts("MATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324");
}
static void prefixes(void)
{
 const size_t starts[]={23,1181,1182,1183,1192,1193,1202,1203,1223};
 for(unsigned n=0;n<9;n++){
  uint8_t b[STORAGE],oracle[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,"a","_x",starts[n]);valid_prefix(&m,b,starts[n]);memcpy(oracle,b,STORAGE);size_t length=starts[n];error_t e=expected(oracle,&length,"a","_x",10,0);error_t x=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,10);assert(e==x&&m.length==length&&!memcmp(b,oracle,STORAGE));
 }
 puts("VALID_PREFIX_CAPACITY9");
}
static void duplicate_and_decode(void)
{
 uint8_t b[STORAGE],oracle[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,"a","_x",12);assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40)==NO_ERROR);assert(m.length==62&&m.dnsHeader->ancount==1);char out[128];size_t rr=decode(b,m.length,12,out,sizeof(out));assert(!strcmp(out,"_services._dns-sd._udp.local")&&rr==42);assert(decode(b,m.length,rr+10,out,sizeof(out))==62&&!strcmp(out,"_x.local"));memcpy(oracle,b,STORAGE);size_t length=m.length;assert(expected(oracle,&length,"a","_x",99,1)==NO_ERROR);assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,99)==NO_ERROR&&m.length==62&&m.dnsHeader->ancount==1&&!memcmp(b,oracle,STORAGE));puts("DUPLICATE_SCRATCH1 INDEPENDENT_DECODE1");
}
static void readonly_service(void)
{
 size_t page=(size_t)sysconf(_SC_PAGESIZE);DnsSdResponderService *s=mmap(NULL,page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(s!=MAP_FAILED);uint8_t b[STORAGE];MdnsMessage m;setup(&m,s,b,"a","_x",12);assert(mprotect(s,page,PROT_READ)==0);assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,s,1)==NO_ERROR&&m.length==62);assert(munmap(s,page)==0);puts("READONLY_SERVICE1");
}
static void callers(void)
{
 for(unsigned legacy=0;legacy<2;legacy++){
  uint8_t qb[46]={0},rb[STORAGE],oracle[STORAGE];MdnsMessage query,response;UdpHeader udp;NetInterface iface;DnsSdResponderContext c;DnsSdResponderService s;
  memset(&iface,0xA5,sizeof(iface));memset(&c,0xA5,sizeof(c));memset(&query,0xA5,sizeof(query));memset(&udp,0xA5,sizeof(udp));setup(&response,&s,rb,"a","_x",12);response.sharedRecordCount=0;iface.dnsSdResponderContext=&c;c.ttl=40;c.numServices=1;c.services=&s;s.state=MDNS_STATE_IDLE;
  query.dnsHeader=(DnsHeader *)qb;query.length=46;query.udpHeader=&udp;udp.srcPort=HTONS(legacy?1234:MDNS_PORT);assert(name("","_services._dns-sd._udp",qb+12)==30);be16(qb+42,DNS_RR_TYPE_PTR);be16(qb+44,DNS_RR_CLASS_IN);DnsQuestion *q=(DnsQuestion *)(qb+42);memcpy(oracle,rb,STORAGE);size_t length=12;assert(expected(oracle,&length,"a","_x",legacy?10:40,0)==NO_ERROR);
  error_t status=dnsSdResponderParseQuestion(&iface,&query,12,q,&response);assert(status==NO_ERROR&&response.length==length&&response.sharedRecordCount==1&&!memcmp(rb,oracle,STORAGE));
 }
 NetInterface iface;memset(&iface,0xA5,sizeof(iface));iface.dnsSdResponderContext=NULL;assert(dnsSdResponderParseQuestion(&iface,NULL,0,NULL,NULL)==NO_ERROR);puts("ACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1");
}
static void unused_instance(void)
{
 uint8_t b[STORAGE],oracle[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,"a","_x",12);memset(s.instanceName,0xA5,sizeof(s.instanceName));memcpy(oracle,b,STORAGE);size_t length=12;assert(expected(oracle,&length,"ignored","_x",9,0)==NO_ERROR);assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,9)==NO_ERROR&&m.length==length&&!memcmp(b,oracle,STORAGE));puts("UNUSED_INSTANCE_POISON1");
}
static void same_service_storage(void)
{
 _Static_assert(sizeof(((DnsSdResponderService *)0)->metadata)>=62,"metadata fixture extent");
 DnsSdResponderService s;MdnsMessage m;uint8_t oracle[STORAGE],before[sizeof(s)];
 memset(&s,0xA5,sizeof(s));memset(&m,0xA5,sizeof(m));strcpy(s.serviceName,"_x");memset(s.metadata,0,12);m.dnsHeader=(DnsHeader *)s.metadata;m.length=12;memset(oracle,0xA5,sizeof(oracle));memcpy(oracle,s.metadata,sizeof(s.metadata));memcpy(before,&s,sizeof(s));size_t length=12;
 assert(expected(oracle,&length,"ignored","_x",40,0)==NO_ERROR);
 assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40)==NO_ERROR&&m.length==length&&!memcmp(s.metadata,oracle,sizeof(s.metadata)));
 size_t start=offsetof(DnsSdResponderService,metadata),end=start+sizeof(s.metadata);assert(!memcmp(&s,before,start)&&!memcmp((uint8_t *)&s+end,before+end,sizeof(s)-end));puts("SAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1");
}
static void invalid_sparse(void)
{
 uint8_t bytes[12],before[12];MdnsMessage m;DnsSdResponderService s;memset(bytes,0xA5,sizeof(bytes));memcpy(before,bytes,sizeof(bytes));memset(&m,0xA5,sizeof(m));memset(&s,0xA5,sizeof(s));m.dnsHeader=(DnsHeader *)bytes;m.length=12;s.serviceName[0]='.';s.serviceName[1]=0;
 assert(dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40)==ERROR_INVALID_NAME&&m.length==12&&!memcmp(bytes,before,sizeof(bytes)));puts("INVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1");
}
static void control(unsigned mode)
{
 uint8_t b[STORAGE],before[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,"a","_x",12);memcpy(before,b,STORAGE);
 if(mode==1){(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,NULL,&s,0);return;}
 if(mode==2){(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,NULL,0);return;}
 if(mode==3){uint8_t *p=calloc(1,1);assert(p);m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,0);return;}
 if(mode==4){uint8_t *p=calloc(1,12);assert(p);m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,0);return;}
 if(mode==5){size_t page=(size_t)sysconf(_SC_PAGESIZE);uint8_t *p=mmap(NULL,page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memset(p,0,page);assert(mprotect(p,page,PROT_READ)==0);m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,0);return;}
 if(mode==6){DnsSdResponderService *p=malloc(sizeof(*p));assert(p);memcpy(p,&s,sizeof(s));volatile uintptr_t saved=(uintptr_t)p;free(p);(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,(const DnsSdResponderService *)saved,0);return;}
 if(mode==7){uint8_t *p=malloc(STORAGE);assert(p);memcpy(p,b,STORAGE);volatile uintptr_t saved=(uintptr_t)p;free(p);m.dnsHeader=(DnsHeader *)saved;(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,0);return;}
 if(mode==8){DnsSdResponderService *p=malloc(sizeof(*p));assert(p);memset(p,0x41,sizeof(*p));p->instanceName[0]='a';p->instanceName[1]=0;(void)dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,p,0);return;}
 if(mode==9){uint8_t same[16]={'a','b','c','d',0};(void)dnsEncodeName((char *)same,same);return;}
 error_t x=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40);
 if(mode==10)assert(x==ERROR_MESSAGE_TOO_LONG);
 if(mode==11)assert(memcmp(b,before,STORAGE)==0);
 if(mode==12)assert(m.length==12);
}
int main(int argc,char **argv)
{
 assert(setlocale(LC_ALL,"C"));unsigned mode=argc>1?(unsigned)atoi(argv[1]):0;if(mode){control(mode);return 1;}
 printf("LAYOUT header=%zu record=%zu service=%zu instance=%zu serviceName=%zu message=%zu\n",sizeof(DnsHeader),sizeof(DnsResourceRecord),sizeof(DnsSdResponderService),offsetof(DnsSdResponderService,instanceName),offsetof(DnsSdResponderService,serviceName),sizeof(MdnsMessage));
 matrix();prefixes();duplicate_and_decode();readonly_service();callers();unused_instance();same_service_storage();if(argc>2&&atoi(argv[2]))invalid_sparse();return 0;
}
