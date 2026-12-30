#define _GNU_SOURCE
#include <assert.h>
#include <limits.h>
#include "core/net.h"
#include "dhcpv6/dhcpv6_client.h"
#include "dhcpv6/dhcpv6_common.h"
#include "dhcpv6/dhcpv6_debug.h"
void testDnsBlock(Dhcpv6ClientContext*,NetInterface*,const Dhcpv6Message*,size_t);
static unsigned checks;
#define CHECK(x) do{checks++;assert(x);}while(0)
int main(int argc,char **argv){assert(argc==2);uint8_t b[sizeof(Dhcpv6Message)+4+48]={0};Dhcpv6Message *m=(Dhcpv6Message*)b;Dhcpv6Option *o=(Dhcpv6Option*)m->options;o->code=htons(DHCPV6_OPT_DNS_SERVERS);o->length=htons(48);const uint8_t bytes[48]={0x20,1,0x0d,0xb8,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0xff,2,0,0,0,0,0,0,0,0,0,0,0,0,0,1};memcpy(o->value,bytes,48);
 if(!strcmp(argv[1],"client")){Dhcpv6ClientContext c={0};NetInterface *i=calloc(1,sizeof(NetInterface));CHECK(i);testDnsBlock(&c,i,m,52);for(size_t k=0;k<3;k++)CHECK(memcmp(&i->ipv6Context.dnsServerList[k],bytes+16*k,16)==0);free(i);}
 else if(!strcmp(argv[1],"guarded")){Dhcpv6ClientContext c={0};NetInterface *i=malloc(sizeof(NetInterface));CHECK(i);memset(i,0xa5,sizeof(*i));NetInterface *before=malloc(sizeof(*i));CHECK(before);memcpy(before,i,sizeof(*i));c.manualDnsConfig=TRUE;testDnsBlock(&c,NULL,NULL,SIZE_MAX);testDnsBlock(&c,i,m,52);CHECK(memcmp(i,before,sizeof(*i))==0);c.manualDnsConfig=FALSE;testDnsBlock(&c,i,m,0);CHECK(memcmp(i,before,sizeof(*i))==0);o->length=htons(15);testDnsBlock(&c,i,m,19);CHECK(memcmp(i,before,sizeof(*i))==0);o->length=htons(17);testDnsBlock(&c,i,m,21);CHECK(memcmp(&i->ipv6Context.dnsServerList[0],bytes,16)==0);CHECK(memcmp(&i->ipv6Context.dnsServerList[1],&before->ipv6Context.dnsServerList[1],2*sizeof(Ipv6Addr))==0);free(before);free(i);}
 else if(!strcmp(argv[1],"dump")){FILE *save=stderr,*f=tmpfile();CHECK(f);stderr=f;CHECK(dhcpv6DumpDnsServersOption(o,0)==NO_ERROR);fflush(f);rewind(f);char text[400]={0};fread(text,1,sizeof(text)-1,f);stderr=save;fclose(f);CHECK(strstr(text,"2001:db8::1\r\n")!=NULL);CHECK(strstr(text,"::1\r\n")!=NULL);CHECK(strstr(text,"ff02::1\r\n")!=NULL);o->length=htons(17);CHECK(dhcpv6DumpDnsServersOption(o,UINT_MAX)==ERROR_INVALID_OPTION);}
 else return 2;printf("PASS %s checks=%u\n",argv[1],checks);return 0;}
