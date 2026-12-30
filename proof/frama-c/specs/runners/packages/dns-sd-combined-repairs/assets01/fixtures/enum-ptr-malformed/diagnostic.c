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
static void observe(const char *instance,const char *name,int fixed,int bad,int control)
{
 const uint8_t owner[30]={9,'_','s','e','r','v','i','c','e','s',7,'_','d','n','s','-','s','d',4,'_','u','d','p',5,'l','o','c','a','l',0};
 const uint8_t payload[10]={2,'_','x',5,'l','o','c','a','l',0};
 uint8_t bytes[1240],before[1240],expected[1240];MdnsMessage m;DnsSdResponderService s;DnsSdResponderContext c;NetContext net;
 memset(bytes,0xA5,sizeof(bytes));memset(bytes,0,12);memset(&m,0xA5,sizeof(m));memset(&s,0,sizeof(s));memset(&c,0,sizeof(c));memset(&net,0,sizeof(net));c.netContext=&net;c.numServices=1;c.services=&s;
 error_t registered=dnsSdResponderRegisterService(&c,0,instance,name,1,2,80,"xy");assert(registered==NO_ERROR&&s.state==MDNS_STATE_INIT);assert(strcmp(s.instanceName,instance)==0&&strcmp(s.serviceName,name)==0);
 size_t measured=mdnsEncodeName("",s.serviceName,".local",NULL);assert(measured==(bad?0:10));m.dnsHeader=(DnsHeader *)bytes;m.length=12;memcpy(before,bytes,sizeof(bytes));memcpy(expected,bytes,sizeof(bytes));
 memcpy(expected+12,owner,sizeof(owner));be16(expected+42,DNS_RR_TYPE_PTR);be16(expected+44,DNS_RR_CLASS_IN);be32(expected+46,40);be16(expected+50,(uint16_t)(bad?0:10));
 if(!bad){assert(strcmp(name,"_x")==0);memcpy(expected+52,payload,sizeof(payload));}
 else if(strcmp(name,"_x.")==0){expected[52]=2;expected[53]='_';expected[54]='x';}
 else{assert(strcmp(name,".")==0);}
 uint16_t answer=1;memcpy(expected+offsetof(DnsHeader,ancount),&answer,sizeof(answer));
 error_t formatted=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40);
 if(fixed&&bad){assert(formatted==ERROR_INVALID_NAME&&m.length==12&&memcmp(bytes,before,sizeof(bytes))==0);}
 else{assert(formatted==NO_ERROR&&m.length==(bad?52:62)&&memcmp(bytes,expected,sizeof(bytes))==0);assert(dnsParseName(m.dnsHeader,m.length,12,0)==42);}
 if(control)assert(formatted==(fixed?NO_ERROR:ERROR_INVALID_NAME));
 printf("OBSERVED fixed=%d bad=%d instance=%s service=%s registration=%d measured=%zu format=%d length=%zu\n",fixed,bad,instance,name,registered,measured,formatted,m.length);
}
int main(int argc,char **argv)
{
 assert(setlocale(LC_ALL,"C"));
 if(argc>1&&strcmp(argv[1],"direct")==0){DnsSdResponderService s;__wrap_dnsSdResponderSendGoodbye(&s);return 1;}
 if(argc>1&&strcmp(argv[1],"reached")==0){DnsSdResponderContext c;NetContext n;DnsSdResponderService s;memset(&c,0,sizeof(c));memset(&n,0,sizeof(n));memset(&s,0,sizeof(s));c.netContext=&n;c.services=&s;c.numServices=1;s.instanceName[0]='a';s.serviceName[0]='x';(void)dnsSdResponderRegisterService(&c,0,"new","_x",0,0,0,"");return 1;}
 int fixed=argc>1&&strcmp(argv[1],"fixed")==0;
 observe("a.","_x",fixed,0,0);
 observe("a",".",fixed,1,argc>2&&strcmp(argv[2],"false-owner")==0);
 observe("a","_x.",fixed,1,0);
 uint8_t bytes[1240],saved[1240];MdnsMessage m;DnsSdResponderService s;memset(bytes,0,sizeof(bytes));memset(&m,0xA5,sizeof(m));memset(&s,0xA5,sizeof(s));m.dnsHeader=(DnsHeader *)bytes;m.length=1233;strcpy(s.serviceName,".");memcpy(saved,bytes,sizeof(bytes));
 error_t status=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40);assert(status==ERROR_MESSAGE_TOO_LONG&&m.length==1233&&memcmp(bytes,saved,sizeof(bytes))==0);
 if(fixed){m.length=12;status=dnsSdResponderFormatServiceEnumPtrRecord(NULL,&m,&s,40);assert(status==ERROR_INVALID_NAME&&m.length==12&&memcmp(bytes,saved,sizeof(bytes))==0);}
 puts(fixed?"REGISTERED_BAD_SERVICES2 INVALID_NAME2 UNCHANGED_PACKET2 UNUSED_INVALID_INSTANCE1 CAPACITY_FIRST_GUARD1 UNUSED_NULL_INTERFACE1 EXCLUDED_GOODBYE_UNREACHED":"REGISTERED_BAD_SERVICES2 ZERO_ENCODER2 ZERO_RDLENGTH2 PARTIAL_TAIL1 UNUSED_INVALID_INSTANCE1 CAPACITY_FIRST_GUARD1 UNUSED_NULL_INTERFACE1 EXCLUDED_GOODBYE_UNREACHED");return 0;
}
