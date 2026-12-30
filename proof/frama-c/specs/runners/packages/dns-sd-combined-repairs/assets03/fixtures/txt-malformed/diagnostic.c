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
   MdnsMessage message;DnsSdResponderService service;DnsSdResponderContext context;NetContext net;
   setup(&message,&service,bytes,"","",12,0);
   memset(&context,0,sizeof(context));memset(&net,0,sizeof(net));
   context.netContext=&net;context.numServices=1;context.services=&service;
   error_t registered=dnsSdResponderRegisterService(&context,0,instance,name,1,2,80,"xy");
   assert(registered==NO_ERROR);assert(service.state==MDNS_STATE_INIT);
   assert(strcmp(service.instanceName,instance)==0&&strcmp(service.serviceName,name)==0);
   assert(service.metadataLen==3&&service.metadata[0]==2&&service.metadata[1]=='x'&&service.metadata[2]=='y');
   size_t encoded=mdnsEncodeName(service.instanceName,service.serviceName,".local",NULL);
   assert(encoded==0);
   memcpy(expected,bytes,sizeof(expected));memcpy(before,bytes,sizeof(before));
   be16(expected+12,DNS_RR_TYPE_TXT);be16(expected+14,DNS_RR_CLASS_IN);be32(expected+16,40);be16(expected+20,3);
   expected[22]=2;expected[23]='x';expected[24]='y';uint16_t answer=1;memcpy(expected+offsetof(DnsHeader,ancount),&answer,2);
   error_t formatted=dnsSdResponderFormatTxtRecord(NULL,&message,&service,0,40);
   if(fixed)
   {
      assert(formatted==ERROR_INVALID_NAME);assert(message.length==12);
      assert(memcmp(bytes,before,sizeof(bytes))==0);
   }
   else
   {
      assert(formatted==NO_ERROR);assert(message.length==25);assert(memcmp(bytes,expected,sizeof(bytes))==0);
      assert(dnsParseName(message.dnsHeader,message.length,12,0)==13);
   }
   if(false_control)assert(formatted==(fixed?NO_ERROR:ERROR_INVALID_NAME));
   printf("OBSERVED fixed=%d instance=%s service=%s registration=%d measured=%zu format=%d length=%zu\n",fixed,instance,name,registered,encoded,formatted,message.length);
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
   int false_control=argc>2&&strcmp(argv[2],"false")==0;
   observe("a.","_x",fixed,false_control);
   observe("a",".",fixed,0);
   uint8_t bytes[MDNS_MESSAGE_MAX_SIZE],before[MDNS_MESSAGE_MAX_SIZE];MdnsMessage m;DnsSdResponderService service;
   setup(&m,&service,bytes,"a.","_x",MDNS_MESSAGE_MAX_SIZE+1,0);memcpy(before,bytes,sizeof(bytes));
   error_t status=dnsSdResponderFormatTxtRecord(NULL,&m,&service,0,40);
   assert(status==ERROR_MESSAGE_TOO_LONG&&m.length==MDNS_MESSAGE_MAX_SIZE+1&&memcmp(bytes,before,sizeof(bytes))==0);
   puts(fixed?"REGISTERED_BAD_NAMES2 ZERO_ENCODER2 INVALID_NAME2 UNCHANGED_PACKET2 CAPACITY_PRECEDENCE1 EXCLUDED_GOODBYE_UNREACHED":"REGISTERED_BAD_NAMES2 ZERO_ENCODER2 FORMAT_NOERROR2 ROOT_OWNER2 CAPACITY_PRECEDENCE1 EXCLUDED_GOODBYE_UNREACHED");
   return 0;
}
