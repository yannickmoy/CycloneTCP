#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <locale.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"
error_t __wrap_dnsSdResponderSendGoodbye(DnsSdResponderService *s){(void)s;abort();}
_Static_assert(__builtin_types_compatible_p(__typeof__(&__wrap_dnsSdResponderSendGoodbye),__typeof__(&dnsSdResponderSendGoodbye)),"Goodbye wrapper type mismatch");
static void be16(uint8_t *p,uint16_t v){p[0]=(uint8_t)(v>>8);p[1]=(uint8_t)v;}
static void be32(uint8_t *p,uint32_t v){p[0]=(uint8_t)(v>>24);p[1]=(uint8_t)(v>>16);p[2]=(uint8_t)(v>>8);p[3]=(uint8_t)v;}
static void observe(const char *instance,const char *name,int fixed,int control)
{
 uint8_t bytes[MDNS_MESSAGE_MAX_SIZE],before[MDNS_MESSAGE_MAX_SIZE],expected[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService s;DnsSdResponderContext c;NetContext net;
 memset(bytes,0xA5,sizeof(bytes));memset(bytes,0,12);memset(&m,0xA5,sizeof(m));memset(&s,0,sizeof(s));memset(&c,0,sizeof(c));memset(&net,0,sizeof(net));c.netContext=&net;c.numServices=1;c.services=&s;
 error_t registered=dnsSdResponderRegisterService(&c,0,instance,name,1,2,80,"xy");assert(registered==NO_ERROR&&s.state==MDNS_STATE_INIT);assert(strcmp(s.instanceName,instance)==0&&strcmp(s.serviceName,name)==0);
 size_t measured=mdnsEncodeName(s.instanceName,s.serviceName,".local",NULL);assert(measured==0);m.dnsHeader=(DnsHeader *)bytes;m.length=12;memcpy(before,bytes,sizeof(bytes));memcpy(expected,bytes,sizeof(bytes));
 be16(expected+12,DNS_RR_TYPE_NSEC);be16(expected+14,DNS_RR_CLASS_IN);be32(expected+16,40);be16(expected+20,7);expected[22]=0;expected[23]=5;const uint8_t bitmap[5]={0,0,0x80,0,0x40};memcpy(expected+24,bitmap,5);uint16_t answer=1;memcpy(expected+offsetof(DnsHeader,ancount),&answer,sizeof(answer));
 error_t formatted=dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,40);
 if(fixed){assert(formatted==ERROR_INVALID_NAME&&m.length==12&&memcmp(bytes,before,sizeof(bytes))==0);}
 else{assert(formatted==NO_ERROR&&m.length==29&&memcmp(bytes,expected,sizeof(bytes))==0);assert(dnsParseName(m.dnsHeader,m.length,12,0)==13);}
 if(control)assert(formatted==(fixed?NO_ERROR:ERROR_INVALID_NAME));
 printf("OBSERVED fixed=%d instance=%s service=%s registration=%d measured=%zu format=%d length=%zu\n",fixed,instance,name,registered,measured,formatted,m.length);
}
int main(int argc,char **argv)
{
 assert(setlocale(LC_ALL,"C"));
 if(argc>1&&strcmp(argv[1],"direct")==0){DnsSdResponderService s;__wrap_dnsSdResponderSendGoodbye(&s);return 1;}
 if(argc>1&&strcmp(argv[1],"reached")==0){DnsSdResponderContext c;NetContext n;DnsSdResponderService s;memset(&c,0,sizeof(c));memset(&n,0,sizeof(n));memset(&s,0,sizeof(s));c.netContext=&n;c.services=&s;c.numServices=1;s.instanceName[0]='a';s.serviceName[0]='x';(void)dnsSdResponderRegisterService(&c,0,"new","_x",0,0,0,"");return 1;}
 int fixed=argc>1&&strcmp(argv[1],"fixed")==0;observe("a.","_x",fixed,argc>2&&strcmp(argv[2],"false-owner")==0);observe("a",".",fixed,0);
 uint8_t bytes[12],saved[12];MdnsMessage m;DnsSdResponderService s;memset(bytes,0,sizeof(bytes));memset(&m,0xA5,sizeof(m));memset(&s,0xA5,sizeof(s));m.dnsHeader=(DnsHeader *)bytes;m.length=1233;strcpy(s.instanceName,"a.");strcpy(s.serviceName,"_x");memcpy(saved,bytes,12);
 error_t status=dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,40);assert(status==ERROR_MESSAGE_TOO_LONG&&m.length==1233&&memcmp(bytes,saved,12)==0);
 if(fixed){m.length=12;status=dnsSdResponderFormatNsecRecord(NULL,&m,&s,0,40);assert(status==ERROR_INVALID_NAME&&m.length==12&&memcmp(bytes,saved,12)==0);}
 puts(fixed?"REGISTERED_BAD_NAMES2 INVALID_OWNER2 UNCHANGED_PACKET2 CAPACITY_PRECEDENCE1 SPARSE_HEADER1 UNUSED_NULL_INTERFACE1 EXCLUDED_GOODBYE_UNREACHED":"REGISTERED_BAD_NAMES2 ZERO_OWNER_ENCODER2 ROOT_OWNER2 CAPACITY_PRECEDENCE1 SPARSE_HEADER1 UNUSED_NULL_INTERFACE1 EXCLUDED_GOODBYE_UNREACHED");return 0;
}
