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
static void setup(NetInterface *i,MdnsResponderContext *c,MdnsMessage *m,DnsSdResponderService *s,uint8_t *b,const char *instance,const char *service,const char *hostname,size_t off,const uint16_t triple[3])
{
   memset(i,0xA5,sizeof(*i));memset(c,0xA5,sizeof(*c));memset(m,0xA5,sizeof(*m));memset(s,0xA5,sizeof(*s));memset(b,0xA5,MDNS_MESSAGE_MAX_SIZE);
   i->mdnsResponderContext=c;m->dnsHeader=(DnsHeader *)b;m->length=off;
   m->dnsHeader->qdcount=0;m->dnsHeader->ancount=0;m->dnsHeader->nscount=0;m->dnsHeader->arcount=0;
   assert(strlen(instance)<sizeof(s->instanceName)&&strlen(service)<sizeof(s->serviceName)&&strlen(hostname)<sizeof(c->hostname));
   strcpy(s->instanceName,instance);strcpy(s->serviceName,service);strcpy(c->hostname,hostname);
   s->priority=triple[0];s->weight=triple[1];s->port=triple[2];
}
static error_t oracle(uint8_t *b,size_t *len,const DnsSdResponderService *s,const char *host,bool_t cf,uint32_t ttl)
{
   uint8_t name[128],target[128];size_t n=owner(s->instanceName,s->serviceName,name),nt=owner("",host,target),off=*len;
   if(off+n>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   memcpy(b+off,name,n);off+=n;
   if(off+sizeof(DnsSrvResourceRecord)>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   be16(b+off,DNS_RR_TYPE_SRV);be16(b+off+2,(uint16_t)(DNS_RR_CLASS_IN|(cf?MDNS_RCLASS_CACHE_FLUSH:0)));
   be32(b+off+4,ttl);be16(b+off+10,s->priority);be16(b+off+12,s->weight);be16(b+off+14,s->port);
   size_t rdlength=off+8;off+=sizeof(DnsSrvResourceRecord);
   if(off+nt>MDNS_MESSAGE_MAX_SIZE)return ERROR_MESSAGE_TOO_LONG;
   memcpy(b+off,target,nt);be16(b+rdlength,(uint16_t)(6+nt));*len=off+nt;
   uint16_t count;memcpy(&count,b+offsetof(DnsHeader,ancount),2);count=(uint16_t)(count+1);memcpy(b+offsetof(DnsHeader,ancount),&count,2);
   return NO_ERROR;
}
static void one(const char *instance,const char *service,const char *host,size_t off,const uint16_t triple[3],bool_t cf,uint32_t ttl)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE],expected[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s,before;
   NetInterface i;MdnsResponderContext c;unsigned char ib[sizeof(i)],cb[sizeof(c)];
   setup(&i,&c,&m,&s,b,instance,service,host,off,triple);memcpy(expected,b,sizeof(b));memcpy(&before,&s,sizeof(s));memcpy(ib,&i,sizeof(i));memcpy(cb,&c,sizeof(c));size_t length=off;
   error_t want=oracle(expected,&length,&before,host,cf,ttl),got=dnsSdResponderFormatSrvRecord(&i,&m,&s,cf,ttl);
   assert(got==want);assert(m.length==length);assert(memcmp(b,expected,sizeof(b))==0);assert(memcmp(&s,&before,sizeof(s))==0);assert(memcmp(&i,ib,sizeof(i))==0);assert(memcmp(&c,cb,sizeof(c))==0);
}
static void duplicate_readonly(void)
{
   long ps=sysconf(_SC_PAGESIZE);assert(ps>0);
   uint8_t *p=mmap(NULL,(size_t)ps,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);
   MdnsMessage *m=(MdnsMessage *)(p+1536);DnsSdResponderService *s=(DnsSdResponderService *)(p+2048);
   NetInterface i;MdnsResponderContext c;const uint16_t triple[3]={1,2,80};setup(&i,&c,m,s,p,"a","_x","host",12,triple);i.mdnsResponderContext=NULL;
   uint8_t n[128];size_t z=owner("a","_x",n);memcpy(p+12,n,z);uint8_t *r=p+12+z;
   memset(r,0,10);be16(r,DNS_RR_TYPE_SRV);be16(r+2,DNS_RR_CLASS_IN);m->length=12+z+10;m->dnsHeader->ancount=1;
   memset(&s->priority,0xA5,sizeof(s->priority));memset(&s->weight,0xA5,sizeof(s->weight));memset(&s->port,0xA5,sizeof(s->port));
   assert(mprotect(p,(size_t)ps,PROT_READ)==0);
   error_t x=dnsSdResponderFormatSrvRecord(&i,m,s,2,UINT32_MAX);assert(x==NO_ERROR);assert(m->length==34);
   assert(munmap(p,(size_t)ps)==0);
}
static void caller(int legacy)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE],e[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s;
   NetInterface i;MdnsResponderContext mc;DnsSdResponderContext c;memset(&c,0xA5,sizeof(c));const uint16_t triple[3]={1,2,80};
   setup(&i,&mc,&m,&s,b,"a","_x","host",44,triple);uint8_t n[128],target[128];size_t z=owner("","_x",n),nt=owner("a","_x",target);memcpy(b+12,n,z);
   uint8_t *r=b+12+z;memset(r,0,10);be16(r,DNS_RR_TYPE_PTR);be16(r+2,DNS_RR_CLASS_IN);be16(r+8,(uint16_t)nt);memcpy(r+10,target,nt);assert(12+z+10+nt==44);m.dnsHeader->ancount=1;
   i.dnsSdResponderContext=&c;c.services=&s;c.numServices=1;c.ttl=40;s.metadataLen=3;s.metadata[0]=2;s.metadata[1]='x';s.metadata[2]='y';
   memcpy(e,b,sizeof(e));size_t length=44;
#if (DNS_SD_ADDITIONAL_RECORDS_SUPPORT == ENABLED)
   assert(oracle(e,&length,&s,"host",!legacy,legacy?10:40)==NO_ERROR);
   size_t nn=owner("a","_x",n);memcpy(e+length,n,nn);length+=nn;be16(e+length,DNS_RR_TYPE_TXT);be16(e+length+2,(uint16_t)(DNS_RR_CLASS_IN|(!legacy?MDNS_RCLASS_CACHE_FLUSH:0)));be32(e+length+4,legacy?10:40);be16(e+length+8,3);length+=10;memcpy(e+length,s.metadata,3);length+=3;
   uint16_t answers=1,additional=2;memcpy(e+offsetof(DnsHeader,ancount),&answers,2);memcpy(e+offsetof(DnsHeader,arcount),&additional,2);assert(length==109);
#endif
   dnsSdResponderGenerateAdditionalRecords(&i,&m,legacy);assert(m.length==length);assert(memcmp(b,e,sizeof(b))==0);
}
static void controls(int mode)
{
   uint8_t b[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s;NetInterface i;MdnsResponderContext c;const uint16_t triple[3]={1,2,80};setup(&i,&c,&m,&s,b,"a","_x","host",12,triple);
   error_t x=NO_ERROR;
   if(mode==1)x=dnsSdResponderFormatSrvRecord(NULL,&m,&s,0,0);
   else if(mode==2)x=dnsSdResponderFormatSrvRecord(&i,NULL,&s,0,0);
   else if(mode==3)x=dnsSdResponderFormatSrvRecord(&i,&m,NULL,0,0);
   else if(mode==4){uint8_t *p=malloc(1);assert(p);*p=0;m.dnsHeader=(DnsHeader *)p;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==5){uint8_t *p=malloc(12);assert(p);memcpy(p,b,12);m.dnsHeader=(DnsHeader *)p;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==6){i.mdnsResponderContext=NULL;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==7){long ps=sysconf(_SC_PAGESIZE);assert(ps>0);uint8_t *p=mmap(NULL,(size_t)ps,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memcpy(p,b,sizeof(b));m.dnsHeader=(DnsHeader *)p;assert(mprotect(p,(size_t)ps,PROT_READ)==0);x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==8){DnsSdResponderService *p=malloc(sizeof(*p));assert(p);memcpy(p,&s,sizeof(s));volatile uintptr_t old=(uintptr_t)p;free(p);x=dnsSdResponderFormatSrvRecord(&i,&m,(const DnsSdResponderService *)old,0,0);}
   else if(mode==9){uint8_t *p=malloc(MDNS_MESSAGE_MAX_SIZE);assert(p);memcpy(p,b,sizeof(b));volatile uintptr_t old=(uintptr_t)p;free(p);m.dnsHeader=(DnsHeader *)old;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==10){MdnsResponderContext *p=malloc(sizeof(*p));assert(p);memcpy(p,&c,sizeof(c));volatile uintptr_t old=(uintptr_t)p;free(p);i.mdnsResponderContext=(MdnsResponderContext *)old;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);}
   else if(mode==11){x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);assert(x!=NO_ERROR);}
   else if(mode==12){m.length=1221;x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);assert(x==NO_ERROR);}
   else if(mode==13){m.length=1205;uint8_t before[MDNS_MESSAGE_MAX_SIZE];memcpy(before,b,sizeof(b));x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);assert(memcmp(before,b,sizeof(b))==0);}
   else if(mode==14){x=dnsSdResponderFormatSrvRecord(&i,&m,&s,0,0);assert(m.length==12);}
   else if(mode==15){uint8_t *p=malloc(MDNS_MESSAGE_MAX_SIZE);assert(p);DnsSdResponderService *q=(DnsSdResponderService *)(p+104);setup(&i,&c,&m,q,p,"a","_x","host",104+offsetof(DnsSdResponderService,instanceName),triple);x=dnsSdResponderFormatSrvRecord(&i,&m,q,0,0);}
   else abort();
   (void)x;
}
int main(int argc,char **argv)
{
   assert(setlocale(LC_ALL,"C"));
   if(argc>1){controls(atoi(argv[1]));return 1;}
   const char *is[]={"a","Desk","",""},*ss[]={"_x","_http._tcp","_x",""},*hosts[]={"host","h.a","","x"};const uint16_t triples[][3]={{0,0,0},{1,2,80},{65535,65535,65535},{123,456,65530}};bool_t fs[]={0,1,2};uint32_t ts[]={0,40,UINT32_MAX};size_t count=0;
   for(size_t a=0;a<4;a++)for(size_t b=0;b<4;b++)for(size_t c=0;c<4;c++)for(size_t d=0;d<3;d++)for(size_t e=0;e<3;e++)
   {
      uint8_t n[128];size_t z=owner(is[a],ss[a],n),nt=owner("",hosts[b],n);size_t offsets[]={12,MDNS_MESSAGE_MAX_SIZE-z,MDNS_MESSAGE_MAX_SIZE-z+1,MDNS_MESSAGE_MAX_SIZE-z-16,MDNS_MESSAGE_MAX_SIZE-z-16+1,MDNS_MESSAGE_MAX_SIZE-z-16-nt,MDNS_MESSAGE_MAX_SIZE-z-16-nt+1};
      for(size_t f=0;f<7;f++){one(is[a],ss[a],hosts[b],offsets[f],triples[c],fs[d],ts[e]);count++;}
   }
   duplicate_readonly();caller(0);caller(1);
   NetInterface i;i.dnsSdResponderContext=NULL;dnsSdResponderGenerateAdditionalRecords(&i,NULL,0);
   printf("MATRIX%zu READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\n",count);
   printf("GEOMETRY record%zu srv%zu header%zu service%zu priority%zu weight%zu port%zu instance%zu interface%zu cache%zu responder%zu hostname%zu message%zu additional%d\n",sizeof(DnsResourceRecord),sizeof(DnsSrvResourceRecord),sizeof(DnsHeader),sizeof(DnsSdResponderService),offsetof(DnsSdResponderService,priority),offsetof(DnsSdResponderService,weight),offsetof(DnsSdResponderService,port),offsetof(DnsSdResponderService,instanceName),sizeof(NetInterface),offsetof(NetInterface,mdnsResponderContext),sizeof(MdnsResponderContext),offsetof(MdnsResponderContext,hostname),sizeof(MdnsMessage),DNS_SD_ADDITIONAL_RECORDS_SUPPORT);
   return 0;
}
