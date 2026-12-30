/* Source-only draft. No program execution or finding inferred yet. */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"
static void be16(uint8_t *p,uint16_t n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static unsigned get16(const uint8_t *p){return ((unsigned)p[0]<<8)|p[1];}
static size_t name(uint8_t *p,unsigned char instance)
{
 p[0]=1;p[1]=instance;p[2]=2;p[3]='_';p[4]='x';p[5]=5;
 memcpy(p+6,"local",5);p[11]=0;return 12;
}
static size_t scan(const uint8_t *b,size_t len,size_t off)
{
 size_t start=off;
 while(off<len){unsigned n=b[off++];if(n==0){assert(off>start);return off;}assert(n<=63&&n<=len-off);for(unsigned j=0;j<n;j++)assert(b[off+j]!=0);off+=n;}
 assert(0);return 0;
}
static size_t prefix(uint8_t *b,size_t capacity)
{
 assert(capacity>=1232);memset(b,0xA5,capacity);memset(b,0,12);DnsHeader *h=(DnsHeader *)b;h->ancount=8;
 size_t o=12;
 for(unsigned k=0;k<8;k++){
  o+=name(b+o,(unsigned char)('b'+k));be16(b+o,DNS_RR_TYPE_TXT);be16(b+o+2,DNS_RR_CLASS_IN);memset(b+o+4,0,4);be16(b+o+8,126);o+=10;b[o++]=125;memset(b+o,'x',125);o+=125;
 }
 assert(o==1196);size_t p=12;
 for(unsigned k=0;k<8;k++){
  size_t end=scan(b,o,p);assert(end-p==12&&b[p+1]==(unsigned char)('b'+k));p=end;assert(get16(b+p)==DNS_RR_TYPE_TXT&&get16(b+p+2)==DNS_RR_CLASS_IN&&get16(b+p+8)==126);p+=10;assert(b[p]==125);for(unsigned j=1;j<126;j++)assert(b[p+j]=='x');p+=126;
 }
 assert(p==o);return o;
}
int main(int argc,char **argv)
{
 assert(argc==3);int fixed=strcmp(argv[1],"fixed")==0;int mode=atoi(argv[2]);assert(mode>=0&&mode<=2);
 size_t capacity=mode==1?1232:1240;uint8_t *b=malloc(capacity);assert(b);size_t initial=prefix(b,capacity);MdnsMessage m;DnsSdResponderService service;
 memset(&m,0xA5,sizeof(m));memset(&service,0xA5,sizeof(service));m.dnsHeader=(DnsHeader *)b;m.length=initial;strcpy(service.instanceName,"a");strcpy(service.serviceName,"_x");
 uint8_t *saved=malloc(capacity);assert(saved);memcpy(saved,b,capacity);
 error_t x=dnsSdResponderFormatNsecRecord(NULL,&m,&service,1,7);
 printf("CAPACITY fixed=%d mode=%d allocation=%zu prefix=%zu result=%d length=%zu count=%u\n",fixed,mode,capacity,initial,(int)x,m.length,(unsigned)m.dnsHeader->ancount);fflush(stdout);
 if(fixed){
  size_t end=initial+name(saved+initial,'a');be16(saved+end,DNS_RR_TYPE_NSEC);be16(saved+end+2,DNS_RR_CLASS_IN|MDNS_RCLASS_CACHE_FLUSH);saved[end+4]=0;saved[end+5]=0;saved[end+6]=0;saved[end+7]=7;
  assert(x==ERROR_MESSAGE_TOO_LONG&&m.length==initial&&m.dnsHeader->ancount==8&&memcmp(b,saved,capacity)==0);
  if(mode==2)assert(x==NO_ERROR);
  free(saved);free(b);return 0;
 }
 if(mode==2)assert(m.length<=MDNS_MESSAGE_MAX_SIZE);
 assert(x==NO_ERROR&&m.length==1237&&m.dnsHeader->ancount==9);
 size_t p=scan(b,m.length,initial);assert(p-initial==12&&b[initial+1]=='a');assert(get16(b+p)==DNS_RR_TYPE_NSEC&&get16(b+p+2)==(DNS_RR_CLASS_IN|MDNS_RCLASS_CACHE_FLUSH)&&get16(b+p+8)==19);p+=10;
 size_t end=scan(b,m.length,p);assert(end-p==12&&memcmp(b+p,b+initial,12)==0);p=end;assert(b[p++]==0&&b[p++]==5);const uint8_t bitmap[5]={0,0,0x80,0,0x40};assert(memcmp(b+p,bitmap,5)==0&&p+5==m.length);
 free(saved);free(b);return 0;
}
