#define main inherited_fixture_main
#include "base_fixture.c"
#undef main

error_t __wrap_dnsSdResponderSendGoodbye(DnsSdResponderService *service)
{
   (void)service;
   abort();
}
_Static_assert(__builtin_types_compatible_p(__typeof__(&__wrap_dnsSdResponderSendGoodbye),__typeof__(&dnsSdResponderSendGoodbye)),"Goodbye wrapper type mismatch");

static void observe(const char *instance,const char *name,int fixed,int false_control)
{
   uint8_t bytes[MDNS_MESSAGE_MAX_SIZE],expected[MDNS_MESSAGE_MAX_SIZE],before[MDNS_MESSAGE_MAX_SIZE];
   MdnsMessage message;DnsSdResponderService service;DnsSdResponderContext context;NetContext net;NetInterface iface;MdnsResponderContext responder;
   const uint16_t triple[3]={1,2,80};setup(&iface,&responder,&message,&service,bytes,"","","host",12,triple);
   memset(&context,0,sizeof(context));memset(&net,0,sizeof(net));
   context.netContext=&net;context.numServices=1;context.services=&service;
   error_t registered=dnsSdResponderRegisterService(&context,0,instance,name,1,2,80,"xy");
   assert(registered==NO_ERROR);assert(service.state==MDNS_STATE_INIT);
   assert(strcmp(service.instanceName,instance)==0&&strcmp(service.serviceName,name)==0);
   assert(service.priority==1&&service.weight==2&&service.port==80);
   size_t encoded=mdnsEncodeName(service.instanceName,service.serviceName,".local",NULL);assert(encoded==0);
   memcpy(expected,bytes,sizeof(expected));memcpy(before,bytes,sizeof(before));
   be16(expected+12,DNS_RR_TYPE_SRV);be16(expected+14,DNS_RR_CLASS_IN);be32(expected+16,40);be16(expected+20,18);be16(expected+22,1);be16(expected+24,2);be16(expected+26,80);
   uint8_t target[128];size_t nt=owner("","host",target);assert(nt==12);memcpy(expected+28,target,nt);uint16_t answer=1;memcpy(expected+offsetof(DnsHeader,ancount),&answer,2);
   error_t formatted=dnsSdResponderFormatSrvRecord(&iface,&message,&service,0,40);
   if(fixed){assert(formatted==ERROR_INVALID_NAME);assert(message.length==12);assert(memcmp(bytes,before,sizeof(bytes))==0);}
   else{assert(formatted==NO_ERROR);assert(message.length==40);assert(memcmp(bytes,expected,sizeof(bytes))==0);assert(dnsParseName(message.dnsHeader,message.length,12,0)==13);}
   if(false_control)assert(formatted==(fixed?NO_ERROR:ERROR_INVALID_NAME));
   printf("OBSERVED fixed=%d instance=%s service=%s registration=%d measured=%zu format=%d length=%zu\n",fixed,instance,name,registered,encoded,formatted,message.length);
}
static void observe_host(int fixed,int false_control)
{
   uint8_t bytes[MDNS_MESSAGE_MAX_SIZE],expected[MDNS_MESSAGE_MAX_SIZE],before[MDNS_MESSAGE_MAX_SIZE];MdnsMessage message;DnsSdResponderService service;NetInterface iface;MdnsResponderContext responder;const uint16_t triple[3]={1,2,80};
   setup(&iface,&responder,&message,&service,bytes,"a","_x",".",12,triple);size_t encoded=mdnsEncodeName("",responder.hostname,".local",NULL);assert(encoded==0);memcpy(expected,bytes,sizeof(bytes));memcpy(before,bytes,sizeof(before));
   uint8_t name[128];size_t n=owner("a","_x",name);assert(n==12);memcpy(expected+12,name,n);be16(expected+24,DNS_RR_TYPE_SRV);be16(expected+26,DNS_RR_CLASS_IN);be32(expected+28,40);if(!fixed)be16(expected+32,6);be16(expected+34,1);be16(expected+36,2);be16(expected+38,80);uint16_t answer=(uint16_t)!fixed;memcpy(expected+offsetof(DnsHeader,ancount),&answer,2);
   error_t formatted=dnsSdResponderFormatSrvRecord(&iface,&message,&service,0,40);assert(formatted==(fixed?ERROR_INVALID_NAME:NO_ERROR));assert(message.length==(size_t)(fixed?12:40));assert(memcmp(bytes,expected,sizeof(bytes))==0);assert(memcmp(bytes,before,sizeof(bytes))!=0);if(!fixed)assert(dnsParseName(message.dnsHeader,message.length,40,0)==0);
   if(false_control)assert(formatted==(fixed?NO_ERROR:ERROR_INVALID_NAME));
   printf("DIRECT_HOST fixed=%d hostname=. measured=%zu format=%d length=%zu rdlength_written=%d partial_owner_header=1 SET_HOSTNAME_UNEXECUTED\n",fixed,encoded,formatted,message.length,!fixed);
}
int main(int argc,char **argv)
{
   assert(setlocale(LC_ALL,"C"));
   if(argc>1&&strcmp(argv[1],"direct")==0){DnsSdResponderService s;__wrap_dnsSdResponderSendGoodbye(&s);return 1;}
   if(argc>1&&strcmp(argv[1],"reached")==0)
   {
      DnsSdResponderContext c;NetContext n;DnsSdResponderService s;
      memset(&c,0,sizeof(c));memset(&n,0,sizeof(n));memset(&s,0,sizeof(s));c.netContext=&n;c.services=&s;c.numServices=1;s.instanceName[0]='a';s.serviceName[0]='x';
      (void)dnsSdResponderRegisterService(&c,0,"new","_x",0,0,0,"");return 1;
   }
   int fixed=argc>1&&strcmp(argv[1],"fixed")==0;
   observe("a.","_x",fixed,argc>2&&strcmp(argv[2],"false-owner")==0);observe("a",".",fixed,0);observe_host(fixed,argc>2&&strcmp(argv[2],"false-host")==0);
   uint8_t bytes[MDNS_MESSAGE_MAX_SIZE],before[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService service;NetInterface iface;MdnsResponderContext responder;const uint16_t triple[3]={1,2,80};
   setup(&iface,&responder,&m,&service,bytes,"a.","_x","host",MDNS_MESSAGE_MAX_SIZE+1,triple);iface.mdnsResponderContext=NULL;memcpy(before,bytes,sizeof(bytes));
   error_t status=dnsSdResponderFormatSrvRecord(&iface,&m,&service,0,40);assert(status==ERROR_MESSAGE_TOO_LONG&&m.length==MDNS_MESSAGE_MAX_SIZE+1&&memcmp(bytes,before,sizeof(bytes))==0);
   if(fixed)
   {
      uint8_t sparse[12],saved[12];memset(sparse,0xA5,sizeof(sparse));memset(&m,0xA5,sizeof(m));memset(&service,0xA5,sizeof(service));memset(&iface,0xA5,sizeof(iface));
      iface.mdnsResponderContext=NULL;m.dnsHeader=(DnsHeader *)sparse;m.length=12;m.dnsHeader->qdcount=0;m.dnsHeader->ancount=0;m.dnsHeader->nscount=0;m.dnsHeader->arcount=0;strcpy(service.instanceName,"a.");strcpy(service.serviceName,"_x");memcpy(saved,sparse,sizeof(saved));
      status=dnsSdResponderFormatSrvRecord(&iface,&m,&service,0,40);assert(status==ERROR_INVALID_NAME&&m.length==12&&memcmp(sparse,saved,sizeof(sparse))==0);
   }
   puts(fixed?"REGISTERED_BAD_NAMES2 INVALID_OWNER2 UNCHANGED_PACKET2 DIRECT_BAD_HOST1 INVALID_TARGET1 PARTIAL_HEADER1 CAPACITY_PRECEDENCE1 UNUSED_NULL_RESPONDER1 EXCLUDED_GOODBYE_UNREACHED":"REGISTERED_BAD_NAMES2 ZERO_OWNER_ENCODER2 ROOT_OWNER2 DIRECT_BAD_HOST1 MISSING_TARGET1 CAPACITY_PRECEDENCE1 EXCLUDED_GOODBYE_UNREACHED");
   return 0;
}
