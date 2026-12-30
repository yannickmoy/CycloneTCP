#define _GNU_SOURCE
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <locale.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"

static size_t labels(const char *s,uint8_t *d,size_t o)
{
   if(!*s)return o;
   const char *b=s;
   for(;;s++)
   {
      if(*s=='.'||!*s)
      {
         size_t n=(size_t)(s-b);assert(n>0&&n<=63);d[o++]=(uint8_t)n;
         memcpy(d+o,b,n);o+=n;
         if(!*s)break;
         b=s+1;
      }
   }
   return o;
}
static size_t owner(const char *i,const char *s,uint8_t *out)
{
   size_t n=labels(i,out,0);n=labels(s,out,n);n=labels("local",out,n);out[n++]=0;return n;
}
static void be16(uint8_t *p,uint16_t n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void be32(uint8_t *p,uint32_t n){p[0]=(uint8_t)(n>>24);p[1]=(uint8_t)(n>>16);p[2]=(uint8_t)(n>>8);p[3]=(uint8_t)n;}
static void setup(MdnsMessage *m,DnsSdResponderService *s,uint8_t *b,const char *i,const char *n,size_t off,size_t ml)
{
   memset(m,0xA5,sizeof(*m));memset(s,0xA5,sizeof(*s));memset(b,0xA5,MDNS_MESSAGE_MAX_SIZE);
   m->dnsHeader=(DnsHeader *)b;m->length=off;
   m->dnsHeader->qdcount=0;m->dnsHeader->ancount=0;m->dnsHeader->nscount=0;m->dnsHeader->arcount=0;
   assert(strlen(i)<sizeof(s->instanceName)&&strlen(n)<sizeof(s->serviceName));
   strcpy(s->instanceName,i);strcpy(s->serviceName,n);s->metadataLen=ml;
   assert(ml<=sizeof(s->metadata));for(size_t k=0;k<ml;k++)s->metadata[k]=(uint8_t)(k*17U+3U);
}
static error_t oracle(uint8_t *b,size_t *len,const DnsSdResponderService *s,bool_t cf,uint32_t ttl)
{
   uint8_t name[128];size_t n=owner(s->instanceName,s->serviceName,name),off=*len;
   if(off+n>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   memcpy(b+off,name,n);off+=n;
   if(off+sizeof(DnsResourceRecord)>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   be16(b+off,DNS_RR_TYPE_TXT);be16(b+off+2,(uint16_t)(DNS_RR_CLASS_IN|(cf?MDNS_RCLASS_CACHE_FLUSH:0)));
   be32(b+off+4,ttl);be16(b+off+8,(uint16_t)s->metadataLen);off+=sizeof(DnsResourceRecord);
   if(off+s->metadataLen>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   memcpy(b+off,s->metadata,s->metadataLen);*len=off+s->metadataLen;
   uint16_t count;memcpy(&count,b+offsetof(DnsHeader,ancount),2);count=(uint16_t)(count+1);memcpy(b+offsetof(DnsHeader,ancount),&count,2);
   return NO_ERROR;
}
static void one(const char *i,const char *n,size_t off,size_t ml,bool_t cf,uint32_t ttl)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE],expected[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s,before;
   setup(&m,&s,b,i,n,off,ml);memcpy(expected,b,sizeof(b));memcpy(&before,&s,sizeof(s));size_t length=off;
   error_t want=oracle(expected,&length,&before,cf,ttl),got=dnsSdResponderFormatTxtRecord(NULL,&m,&s,cf,ttl);
   assert(got==want);assert(m.length==length);assert(memcmp(b,expected,sizeof(b))==0);assert(memcmp(&s,&before,sizeof(s))==0);
}
static void duplicate_readonly(void)
{
   long ps=sysconf(_SC_PAGESIZE);assert(ps>0);
   uint8_t *p=mmap(NULL,(size_t)ps,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);
   MdnsMessage *m=(MdnsMessage *)(p+1536);DnsSdResponderService *s=(DnsSdResponderService *)(p+2048);
   setup(m,s,p,"a","_x",12,3);uint8_t n[128];size_t z=owner("a","_x",n);memcpy(p+12,n,z);
   uint8_t *r=p+12+z;memset(r,0,10);be16(r,DNS_RR_TYPE_TXT);be16(r+2,DNS_RR_CLASS_IN);
   m->length=12+z+10;m->dnsHeader->ancount=1;s->metadataLen=(size_t)-1;
   assert(mprotect(p,(size_t)ps,PROT_READ)==0);
   error_t x=dnsSdResponderFormatTxtRecord(NULL,m,s,2,UINT32_MAX);assert(x==NO_ERROR);assert(m->length==34);
   assert(munmap(p,(size_t)ps)==0);
}
static void caller(int legacy)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE],e[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s;
   NetInterface i;DnsSdResponderContext c;memset(&i,0xA5,sizeof(i));memset(&c,0xA5,sizeof(c));
   setup(&m,&s,b,"a","_x",34,3);uint8_t n[128];size_t z=owner("a","_x",n);memcpy(b+12,n,z);
   uint8_t *r=b+12+z;memset(r,0,10);be16(r,DNS_RR_TYPE_SRV);be16(r+2,DNS_RR_CLASS_IN);m.dnsHeader->ancount=1;
   i.dnsSdResponderContext=&c;c.services=&s;c.numServices=1;c.ttl=40;
   memcpy(e,b,sizeof(e));size_t length=34;
#if (DNS_SD_ADDITIONAL_RECORDS_SUPPORT == ENABLED)
   assert(oracle(e,&length,&s,!legacy,legacy?10:40)==NO_ERROR);
   uint16_t a=1;memcpy(e+offsetof(DnsHeader,ancount),&a,2);memcpy(e+offsetof(DnsHeader,arcount),&a,2);
#endif
   dnsSdResponderGenerateAdditionalRecords(&i,&m,legacy);assert(m.length==length);assert(memcmp(b,e,sizeof(b))==0);
}
static void controls(int mode)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s;setup(&m,&s,b,"a","_x",12,3);
   error_t x=NO_ERROR;
   if(mode==1)x=dnsSdResponderFormatTxtRecord(NULL,NULL,&s,0,0);
   else if(mode==2)x=dnsSdResponderFormatTxtRecord(NULL,&m,NULL,0,0);
   else if(mode==3){uint8_t *p=malloc(1);assert(p);*p=0;m.dnsHeader=(DnsHeader *)p;x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);}
   else if(mode==4){uint8_t *p=malloc(12);assert(p);memcpy(p,b,12);m.dnsHeader=(DnsHeader *)p;x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);}
   else if(mode==5){s.metadataLen=sizeof(s)-offsetof(DnsSdResponderService,metadata)+1;x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);}
   else if(mode==6){long ps=sysconf(_SC_PAGESIZE);uint8_t *p=mmap(NULL,(size_t)ps,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memcpy(p,b,sizeof(b));m.dnsHeader=(DnsHeader *)p;assert(mprotect(p,(size_t)ps,PROT_READ)==0);x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);}
   else if(mode==7){DnsSdResponderService *p=malloc(sizeof(*p));assert(p);memcpy(p,&s,sizeof(s));volatile uintptr_t old=(uintptr_t)p;free(p);x=dnsSdResponderFormatTxtRecord(NULL,&m,(const DnsSdResponderService *)old,0,0);}
   else if(mode==8){uint8_t *p=malloc(MDNS_MESSAGE_MAX_SIZE);assert(p);memcpy(p,b,sizeof(b));volatile uintptr_t old=(uintptr_t)p;free(p);m.dnsHeader=(DnsHeader *)old;x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);}
   else if(mode==9){x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);assert(x!=NO_ERROR);}
   else if(mode==10){m.length=1221;x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);assert(x==NO_ERROR);}
   else if(mode==11){m.length=1211;uint8_t before[MDNS_MESSAGE_MAX_SIZE];memcpy(before,b,sizeof(b));x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);assert(memcmp(before,b,sizeof(b))==0);}
   else if(mode==12){x=dnsSdResponderFormatTxtRecord(NULL,&m,&s,0,0);assert(m.length==12);}
   else if(mode==13){uint8_t overlap[MDNS_MESSAGE_MAX_SIZE] __attribute__((aligned(16)));DnsSdResponderService *p=(DnsSdResponderService *)(overlap+104);setup(&m,p,overlap,"a","_x",172,16);x=dnsSdResponderFormatTxtRecord(NULL,&m,p,0,0);}
   else abort();
   (void)x;
}
int main(int argc,char **argv)
{
   assert(setlocale(LC_ALL,"C"));
   if(argc>1){controls(atoi(argv[1]));return 1;}
   const char *is[]={"a","Desk","",""},*ss[]={"_x","_http._tcp","_x",""};size_t mls[]={0,1,3,128};bool_t fs[]={0,1,2};uint32_t ts[]={0,40,UINT32_MAX};size_t count=0;
   for(size_t a=0;a<4;a++)for(size_t b=0;b<4;b++)for(size_t c=0;c<3;c++)for(size_t d=0;d<3;d++)
   {
      uint8_t n[128];size_t z=owner(is[a],ss[a],n),ml=mls[b];size_t offsets[]={12,MDNS_MESSAGE_MAX_SIZE-z,MDNS_MESSAGE_MAX_SIZE-z+1,MDNS_MESSAGE_MAX_SIZE-z-10,MDNS_MESSAGE_MAX_SIZE-z-10+1,MDNS_MESSAGE_MAX_SIZE-z-10-ml,MDNS_MESSAGE_MAX_SIZE-z-10-ml+1};
      for(size_t e=0;e<7;e++){one(is[a],ss[a],offsets[e],ml,fs[c],ts[d]);count++;}
   }
   duplicate_readonly();caller(0);caller(1);
   NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderGenerateAdditionalRecords(&i,NULL,0);
   printf("MATRIX%zu READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\n",count);
   printf("GEOMETRY record%zu header%zu service%zu metadata%zu metadataLen%zu instance%zu interface%zu message%zu additional%d\n",sizeof(DnsResourceRecord),sizeof(DnsHeader),sizeof(DnsSdResponderService),offsetof(DnsSdResponderService,metadata),offsetof(DnsSdResponderService,metadataLen),offsetof(DnsSdResponderService,instanceName),sizeof(NetInterface),sizeof(MdnsMessage),DNS_SD_ADDITIONAL_RECORDS_SUPPORT);
   return 0;
}
