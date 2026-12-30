#define _GNU_SOURCE
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <locale.h>
#include <sys/mman.h>
#include <unistd.h>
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
static size_t owner(const char *instance,const char *service,uint8_t *out)
{
 size_t n=part(instance,out);n+=part(service,out+n);n+=part("local",out+n);out[n++]=0;return n;
}
static void setup(MdnsMessage *m,DnsSdResponderService *s,uint8_t *b,const char *instance,const char *name,size_t initial)
{
 memset(m,0xA5,sizeof(*m));memset(s,0xA5,sizeof(*s));memset(b,0xA5,STORAGE);memset(b,0,12);m->dnsHeader=(DnsHeader *)b;m->length=initial;strcpy(s->instanceName,instance);strcpy(s->serviceName,name);
}
static error_t expected(uint8_t *b,size_t *length,const char *instance,const char *service,int cf,uint32_t ttl,int fixed)
{
 uint8_t name[128];size_t n=owner(instance,service,name),o=*length;
 if(o+n>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 memcpy(b+o,name,n);o+=n;if(o+10>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 size_t rr=o;be16(b+rr,DNS_RR_TYPE_NSEC);be16(b+rr+2,(uint16_t)(DNS_RR_CLASS_IN|(cf?MDNS_RCLASS_CACHE_FLUSH:0)));be32(b+rr+4,ttl);o+=10;
 if(o+n+2+(fixed?5:0)>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
 memcpy(b+o,name,n);b[o+n]=0;b[o+n+1]=5;const uint8_t bitmap[5]={0,0,0x80,0,0x40};memcpy(b+o+n+2,bitmap,5);be16(b+rr+8,(uint16_t)(n+7));uint16_t count=1;memcpy(b+offsetof(DnsHeader,ancount),&count,2);*length=o+n+7;return NO_ERROR;
}
static void matrix(int fixed)
{
 const char *instances[]={"","a","a.b","abcdefgh"},*services[]={"","_x","_http._tcp"};const int cfs[]={0,1,-1};const uint32_t ttls[]={0,40,UINT32_MAX};const size_t offsets[]={12,1180,1190,1191,1192,1196,1200,1220,1232,1233};unsigned count=0;
 for(unsigned i=0;i<4;i++)for(unsigned j=0;j<3;j++)for(unsigned c=0;c<3;c++)for(unsigned tt=0;tt<3;tt++)for(unsigned o=0;o<10;o++){
  uint8_t bytes[STORAGE],oracle[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,bytes,instances[i],services[j],offsets[o]);memcpy(oracle,bytes,STORAGE);size_t length=offsets[o];error_t e=expected(oracle,&length,instances[i],services[j],cfs[c],ttls[tt],fixed);error_t result=dnsSdResponderFormatNsecRecord(NULL,&m,&s,cfs[c],ttls[tt]);assert(result==e&&m.length==length&&memcmp(bytes,oracle,STORAGE)==0);count++;
 }
 assert(count==1080);puts("MATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080");
}
static void readonly_duplicate(void)
{
 size_t page=(size_t)sysconf(_SC_PAGESIZE);uint8_t *b=mmap(NULL,page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(b!=MAP_FAILED);memset(b,0,page);DnsSdResponderService s;memset(&s,0xA5,sizeof(s));strcpy(s.instanceName,"a");strcpy(s.serviceName,"_x");MdnsMessage m;memset(&m,0xA5,sizeof(m));m.dnsHeader=(DnsHeader *)b;m.length=34;m.dnsHeader->ancount=1;assert(owner("a","_x",b+12)==12);be16(b+24,DNS_RR_TYPE_NSEC);be16(b+26,DNS_RR_CLASS_IN);be16(b+32,0);assert(mprotect(b,page,PROT_READ)==0);assert(dnsSdResponderFormatNsecRecord(NULL,&m,&s,1,1)==NO_ERROR&&m.length==34);assert(munmap(b,page)==0);puts("READONLY_SHORT_DUPLICATE1");
}
static void callers(void)
{
 for(unsigned legacy=0;legacy<2;legacy++){
  uint8_t qb[28]={0},rb[STORAGE],oracle[STORAGE];MdnsMessage query,response;UdpHeader udp;NetInterface iface;DnsSdResponderContext c;DnsSdResponderService s;
  memset(&iface,0xA5,sizeof(iface));memset(&c,0xA5,sizeof(c));memset(&query,0xA5,sizeof(query));memset(&udp,0xA5,sizeof(udp));setup(&response,&s,rb,"a","_x",12);iface.dnsSdResponderContext=&c;c.ttl=40;c.numServices=1;c.services=&s;s.state=MDNS_STATE_IDLE;
  query.dnsHeader=(DnsHeader *)qb;query.length=28;query.udpHeader=&udp;udp.srcPort=HTONS(legacy?1234:MDNS_PORT);assert(owner("a","_x",qb+12)==12);be16(qb+24,DNS_RR_TYPE_A);be16(qb+26,DNS_RR_CLASS_IN);DnsQuestion *q=(DnsQuestion *)(qb+24);memcpy(oracle,rb,STORAGE);size_t length=12;assert(expected(oracle,&length,"a","_x",!legacy,legacy?10:40,1)==NO_ERROR);
  error_t status=dnsSdResponderParseQuestion(&iface,&query,12,q,&response);assert(status==NO_ERROR&&response.length==length&&memcmp(rb,oracle,STORAGE)==0);
 }
 NetInterface iface;memset(&iface,0xA5,sizeof(iface));iface.dnsSdResponderContext=NULL;assert(dnsSdResponderParseQuestion(&iface,NULL,0,NULL,NULL)==NO_ERROR);puts("ACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1");
}
static void control(unsigned mode)
{
 uint8_t bytes[STORAGE],before[STORAGE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,bytes,"a","_x",12);memcpy(before,bytes,STORAGE);
 if(mode==1){(void)dnsSdResponderFormatNsecRecord(NULL,NULL,&s,0,0);return;}
 if(mode==2){(void)dnsSdResponderFormatNsecRecord(NULL,&m,NULL,0,0);return;}
 if(mode==3){uint8_t *p=malloc(1);assert(p);*p=0;m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,0);return;}
 if(mode==4){uint8_t *p=calloc(1,12);assert(p);m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,0);return;}
 if(mode==5){size_t page=(size_t)sysconf(_SC_PAGESIZE);uint8_t *p=mmap(NULL,page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memset(p,0,page);assert(mprotect(p,page,PROT_READ)==0);m.dnsHeader=(DnsHeader *)p;(void)dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,0);return;}
 if(mode==6){DnsSdResponderService *p=malloc(sizeof(*p));assert(p);memcpy(p,&s,sizeof(s));volatile uintptr_t saved=(uintptr_t)p;free(p);(void)dnsSdResponderFormatNsecRecord(NULL,&m,(const DnsSdResponderService *)saved,0,0);return;}
 if(mode==7){uint8_t *p=malloc(STORAGE);assert(p);memcpy(p,bytes,STORAGE);volatile uintptr_t saved=(uintptr_t)p;free(p);m.dnsHeader=(DnsHeader *)saved;(void)dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,0);return;}
 error_t x=dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,40);
 if(mode==8)assert(x==ERROR_MESSAGE_TOO_LONG);
 if(mode==9)assert(memcmp(bytes,before,STORAGE)==0);
 if(mode==10)assert(bytes[50]==0);
}
int main(int argc,char **argv)
{
 assert(setlocale(LC_ALL,"C"));int fixed=argc>1&&strcmp(argv[1],"fixed")==0;if(argc>2){control((unsigned)atoi(argv[2]));return 1;}
 printf("LAYOUT header=%zu record=%zu service=%zu instance=%zu serviceName=%zu message=%zu\n",sizeof(DnsHeader),sizeof(DnsResourceRecord),sizeof(DnsSdResponderService),offsetof(DnsSdResponderService,instanceName),offsetof(DnsSdResponderService,serviceName),sizeof(MdnsMessage));
 matrix(fixed);readonly_duplicate();callers();return 0;
}
