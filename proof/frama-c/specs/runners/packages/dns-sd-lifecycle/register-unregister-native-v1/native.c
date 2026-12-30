#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "core/ip.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <sys/mman.h>
#ifdef NDEBUG
#error Assertions required
#endif
_Static_assert(DNS_SD_RESPONDER_SUPPORT==ENABLED && MDNS_RESPONDER_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED,"profile");
_Static_assert(DNS_SD_MAX_INSTANCE_NAME_LEN==32 && DNS_SD_MAX_SERVICE_NAME_LEN==32 && DNS_SD_MAX_METADATA_LEN==128,"bounds");
static unsigned active,creates,sends,deletes,frees,sets,udps,positives,records,errors,locks,unlocks,acquires,releases,goodbyes;
static error_t goodbye_result;
static NetContext *network;
static uintptr_t allocated_address,freed_address;
static int expected_partial_answers;
static error_t create_result,send_result,set_result,udp_results[2];
static const DnsSdResponderService *tracked;
static char events[64];static unsigned event_count;
static uint8_t before_send[MDNS_MESSAGE_MAX_SIZE];static size_t packet_length;
static void event(char e){if(active){assert(event_count+1<sizeof(events));events[event_count++]=e;events[event_count]=0;}}
static unsigned be16(const uint8_t*p){return ((unsigned)p[0]<<8)|p[1];}
static uint32_t be32(const uint8_t*p){return ((uint32_t)p[0]<<24)|((uint32_t)p[1]<<16)|((uint32_t)p[2]<<8)|p[3];}
/* Independent bounded label oracle, only for valid finite names. */
static void component(uint8_t*out,size_t*off,const char*s){while(*s){const char*d=strchr(s,'.');size_t n=d?(size_t)(d-s):strlen(s);assert(n>0&&n<=63);out[(*off)++]=(uint8_t)n;memcpy(out+*off,s,n);*off+=n;if(!d)break;s=d+1;}}
static size_t owner(uint8_t*out,const char*a,const char*b){size_t n=0;component(out,&n,a);component(out,&n,b);component(out,&n,"local");out[n++]=0;return n;}
static void packet(const MdnsMessage*m)
{
 const uint8_t*p=(const uint8_t*)m->dnsHeader;
 uint8_t name[256],host[128],service[128],enumeration[128];
 size_t nn=owner(name,tracked->instanceName,tracked->serviceName);
 size_t hn=owner(host,"",tracked->context->interface->mdnsResponderContext->hostname);
 size_t sn=owner(service,"",tracked->serviceName),en=owner(enumeration,"","_services._dns-sd._udp");
 assert(m->length>=12&&m->length<=sizeof(before_send));packet_length=m->length;
 assert(m->dnsHeader->id==0&&m->dnsHeader->qr==1&&m->dnsHeader->aa==1&&m->dnsHeader->opcode==0&&m->dnsHeader->tc==0&&m->dnsHeader->rd==0&&m->dnsHeader->ra==0&&m->dnsHeader->z==0&&m->dnsHeader->rcode==0);
 assert(m->dnsHeader->qdcount==0&&m->dnsHeader->ancount==4&&m->dnsHeader->nscount==0&&m->dnsHeader->arcount==0&&m->sharedRecordCount==0);
 size_t off=12;
 assert(!memcmp(p+off,enumeration,en));off+=en;
 assert(be16(p+off)==DNS_RR_TYPE_PTR&&be16(p+off+2)==DNS_RR_CLASS_IN&&be32(p+off+4)==0&&be16(p+off+8)==sn);off+=10;
 assert(!memcmp(p+off,service,sn));off+=sn;
 assert(!memcmp(p+off,service,sn));off+=sn;
 assert(be16(p+off)==DNS_RR_TYPE_PTR&&be16(p+off+2)==DNS_RR_CLASS_IN&&be32(p+off+4)==0&&be16(p+off+8)==nn);off+=10;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(be16(p+off)==DNS_RR_TYPE_SRV&&be16(p+off+2)==(MDNS_RCLASS_CACHE_FLUSH|DNS_RR_CLASS_IN)&&be32(p+off+4)==0&&be16(p+off+8)==6+hn);off+=10;
 assert(be16(p+off)==tracked->priority&&be16(p+off+2)==tracked->weight&&be16(p+off+4)==tracked->port);off+=6;
 assert(!memcmp(p+off,host,hn));off+=hn;
 assert(!memcmp(p+off,name,nn));off+=nn;
 assert(be16(p+off)==DNS_RR_TYPE_TXT&&be16(p+off+2)==(MDNS_RCLASS_CACHE_FLUSH|DNS_RR_CLASS_IN)&&be32(p+off+4)==0&&be16(p+off+8)==tracked->metadataLen);off+=10;
 assert(!memcmp(p+off,tracked->metadata,tracked->metadataLen));off+=tracked->metadataLen;
 assert(off==m->length);records+=4;memcpy(before_send,p,packet_length);
}
error_t __real_mdnsCreateMessage(MdnsMessage*,bool_t);
error_t __wrap_mdnsCreateMessage(MdnsMessage*m,bool_t q){event('C');if(active){creates++;assert(q==TRUE);}error_t e=__real_mdnsCreateMessage(m,q);if(active){create_result=e;if(!e)allocated_address=(uintptr_t)m->buffer;}return e;}
error_t __real_mdnsSendMessage(NetInterface*,const MdnsMessage*,const IpAddr*,uint_t);
error_t __wrap_mdnsSendMessage(NetInterface*i,const MdnsMessage*m,const IpAddr*d,uint_t port){event('S');if(active){sends++;assert(i==tracked->context->interface&&d==NULL&&port==MDNS_PORT);packet(m);}error_t e=__real_mdnsSendMessage(i,m,d,port);if(active)send_result=e;return e;}
void __real_mdnsDeleteMessage(MdnsMessage*);
void __wrap_mdnsDeleteMessage(MdnsMessage*m){event('D');if(active){deletes++;assert((uintptr_t)m->buffer==allocated_address);if(expected_partial_answers>=0){assert(!sends&&m->dnsHeader->ancount==(unsigned)expected_partial_answers&&m->dnsHeader->qdcount==0&&m->dnsHeader->nscount==0&&m->dnsHeader->arcount==0);assert(m->length>=sizeof(DnsHeader));}if(sends){const uint8_t*p=(const uint8_t*)m->dnsHeader;assert(m->length==packet_length&&be16(p+4)==0&&be16(p+6)==4&&be16(p+8)==0&&be16(p+10)==0);assert(!memcmp(p+12,before_send+12,packet_length-12));}}__real_mdnsDeleteMessage(m);if(active)assert(m->buffer==NULL&&m->length==0);}
void __real_netBufferFree(NetBuffer*);
void __wrap_netBufferFree(NetBuffer*b){event('F');if(active){frees++;freed_address=(uintptr_t)b;assert(freed_address==allocated_address);}__real_netBufferFree(b);}
error_t __real_netBufferSetLength(NetBuffer*,size_t);
error_t __wrap_netBufferSetLength(NetBuffer*b,size_t n){event('L');if(active){sets++;assert((uintptr_t)b==allocated_address);}error_t e=__real_netBufferSetLength(b,n);if(active)set_result=e;return e;}
error_t __real_udpSendBuffer(NetContext*,NetInterface*,const IpAddr*,uint16_t,const IpAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*);
error_t __wrap_udpSendBuffer(NetContext*n,NetInterface*i,const IpAddr*s,uint16_t sp,const IpAddr*d,uint16_t dp,NetBuffer*b,size_t o,NetTxAncillary*a){event('U');if(active){assert(udps<2&&n==i->netContext&&s==NULL&&sp==MDNS_PORT&&dp==MDNS_PORT&&a->ttl==255);assert(d->length==(udps?16:4));udps++;}error_t e=__real_udpSendBuffer(n,i,s,sp,d,dp,b,o,a);if(active)udp_results[udps-1]=e;return e;}
error_t __wrap_ipSendDatagram(NetInterface*i,const IpPseudoHeader*p,NetBuffer*b,size_t o,NetTxAncillary*a){(void)i;(void)p;(void)b;(void)o;(void)a;fputs("EXCLUDED_IP_DATAGRAM\n",stderr);abort();}
#define MATCH(fn) _Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__real_ ## fn)),"real " #fn);_Static_assert(__builtin_types_compatible_p(__typeof__(&fn),__typeof__(&__wrap_ ## fn)),"wrap " #fn)
MATCH(mdnsCreateMessage);MATCH(mdnsSendMessage);MATCH(mdnsDeleteMessage);MATCH(netBufferFree);MATCH(netBufferSetLength);MATCH(udpSendBuffer);
_Static_assert(__builtin_types_compatible_p(__typeof__(&ipSendDatagram),__typeof__(&__wrap_ipSendDatagram)),"IP boundary type");
void __real_netLock(NetContext*);
void __wrap_netLock(NetContext*n){event('K');if(active){locks++;assert(n==network);}__real_netLock(n);}
void __real_netUnlock(NetContext*);
void __wrap_netUnlock(NetContext*n){event('R');if(active){unlocks++;assert(n==network);}__real_netUnlock(n);}
void __real_osAcquireMutex(OsMutex*);
void __wrap_osAcquireMutex(OsMutex*m){event('A');if(active)acquires++;__real_osAcquireMutex(m);}
void __real_osReleaseMutex(OsMutex*);
void __wrap_osReleaseMutex(OsMutex*m){event('B');if(active)releases++;__real_osReleaseMutex(m);}
error_t __real_dnsSdResponderSendGoodbye(DnsSdResponderService*);
error_t __wrap_dnsSdResponderSendGoodbye(DnsSdResponderService*s){event('G');if(active){goodbyes++;assert(s==tracked);}error_t e=__real_dnsSdResponderSendGoodbye(s);if(active)goodbye_result=e;return e;}
MATCH(netLock);MATCH(netUnlock);MATCH(osAcquireMutex);MATCH(osReleaseMutex);MATCH(dnsSdResponderSendGoodbye);
static void setup(DnsSdResponderService*s,DnsSdResponderContext*c,MdnsResponderContext*m,NetInterface*i,NetContext*n,unsigned count)
{
 memset(s,0xa5,3*sizeof(*s));memset(c,0xa5,sizeof(*c));memset(m,0xa5,sizeof(*m));memset(i,0,sizeof(*i));memset(n,0,sizeof(*n));
 n->interfaces=i;n->numInterfaces=1;i->netContext=n;i->linkState=FALSE;i->mdnsResponderContext=m;c->interface=i;c->netContext=n;c->services=s;c->numServices=count;strcpy(m->hostname,"node");
 for(unsigned k=0;k<3;k++){s[k].context=c;s[k].state=MDNS_STATE_PROBING;strcpy(s[k].instanceName,"Old");strcpy(s[k].serviceName,"_old._tcp");s[k].priority=257;s[k].weight=513;s[k].port=0x1234;s[k].metadataLen=1;s[k].metadata[0]=0;}
}
static void begin(const DnsSdResponderService*s,NetContext*n)
{
 tracked=s;network=n;active=1;expected_partial_answers=-1;
 creates=sends=deletes=frees=sets=udps=locks=unlocks=acquires=releases=goodbyes=0;
 allocated_address=freed_address=0;event_count=0;events[0]=0;create_result=send_result=set_result=goodbye_result=ERROR_FAILURE;
}
static void finish(error_t e,unsigned oldmode)
{
 assert(e==NO_ERROR&&locks==1&&unlocks==1&&acquires==1&&releases==1);
 if(oldmode<2){assert(!goodbyes&&!creates&&!sends&&!deletes&&!frees&&!sets&&!udps&&!strcmp(events,"KARB"));}
 else if(oldmode==2){assert(goodbyes==1&&goodbye_result==NO_ERROR&&create_result==NO_ERROR&&send_result==NO_ERROR&&set_result==NO_ERROR);assert(creates==1&&sends==1&&deletes==1&&frees==1&&sets==1&&udps==2);assert(udp_results[0]!=NO_ERROR&&udp_results[1]!=NO_ERROR);assert(allocated_address==freed_address&&!strcmp(events,"KAGCSLUUDFRB"));}
 else{assert(goodbyes==1&&goodbye_result==ERROR_INVALID_NAME&&create_result==NO_ERROR);assert(creates==1&&!sends&&deletes==1&&frees==1&&!sets&&!udps&&allocated_address==freed_address&&!strcmp(events,"KAGCDFRB"));errors++;}
 active=0;positives++;
}
static void old_name(DnsSdResponderService*s,MdnsResponderContext*m,unsigned mode)
{
 if(mode==0)s->instanceName[0]=0;
 if(mode==1)s->serviceName[0]=0;
 if(mode==3)strcpy(s->serviceName,".");
 if(mode==4)strcpy(s->instanceName,".");
 if(mode==5)strcpy(m->hostname,".");
}
static void metadata_input(char*out,unsigned kind,size_t*extent)
{
 static const char*texts[]={"","a=b","a;b","abc;",";",";;"};
 if(kind<6){strcpy(out,texts[kind]);*extent=strlen(texts[kind])+1;}
 else if(kind==6){memset(out,'x',128);out[128]=0;*extent=129;}
 else if(kind==7){memset(out,'x',127);out[127]=0;*extent=128;}
 else{memset(out,';',129);*extent=129;}
}
/* Independent bounded TXT oracle; no read beyond the supplied finite extent. */
static size_t txt_oracle(uint8_t*out,const char*input,size_t extent)
{
 size_t pos=0,used=0;
 for(;;){size_t end=pos;while(end<extent&&input[end]&&input[end]!=';')end++;assert(end<extent);size_t n=end-pos;if(n>255)n=255;if(n+1>128-used)break;out[used++]=(uint8_t)n;for(size_t k=0;k<n;k++)out[used++]=(uint8_t)input[pos+k];if(!input[end])break;pos=end+1;}
 if(!used)out[used++]=0;
 return used;
}
static void matrix(void)
{
 static const unsigned counts[]={1,2,2,3,3},indices[]={0,0,1,0,2};
 for(unsigned slot=0;slot<5;slot++)for(unsigned old=0;old<6;old++){
  for(unsigned name=0;name<3;name++)for(unsigned meta=0;meta<9;meta++){
   DnsSdResponderService s[3],expected[3];DnsSdResponderContext c,cb;MdnsResponderContext m;NetInterface i;NetContext n;char a[33],b[33],text[129];size_t extent;
   setup(s,&c,&m,&i,&n,counts[slot]);unsigned index=indices[slot];old_name(&s[index],&m,old);
   if(name==0){a[0]=b[0]=0;}else if(name==1){strcpy(a,"New");strcpy(b,"_new._udp");}else{memset(a,'a',32);a[32]=0;memset(b,'b',32);b[32]=0;}
   metadata_input(text,meta,&extent);memcpy(expected,s,sizeof(s));memcpy(&cb,&c,sizeof(c));strcpy(expected[index].instanceName,a);strcpy(expected[index].serviceName,b);expected[index].priority=(uint16_t)(name+100);expected[index].weight=(uint16_t)(name+200);expected[index].port=(uint16_t)(name+300);expected[index].metadataLen=txt_oracle(expected[index].metadata,text,extent);for(unsigned k=0;k<counts[slot];k++)expected[k].state=MDNS_STATE_INIT;
   begin(&s[index],&n);if(old>=3)expected_partial_answers=(int)old-3;finish(dnsSdResponderRegisterService(&c,index,a,b,(uint16_t)(name+100),(uint16_t)(name+200),(uint16_t)(name+300),text),old);assert(!memcmp(s,expected,sizeof(s))&&!memcmp(&c,&cb,sizeof(c)));
  }
  DnsSdResponderService s[3],expected[3];DnsSdResponderContext c,cb;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,counts[slot]);unsigned index=indices[slot];old_name(&s[index],&m,old);memcpy(expected,s,sizeof(s));memcpy(&cb,&c,sizeof(c));expected[index].instanceName[0]=expected[index].serviceName[0]=0;begin(&s[index],&n);if(old>=3)expected_partial_answers=(int)old-3;finish(dnsSdResponderUnregisterService(&c,index),old);assert(!memcmp(s,expected,sizeof(s))&&!memcmp(&c,&cb,sizeof(c)));
 }
}
static unsigned early_cases,alias_cases,sparse_cases;
static void early(void)
{
 DnsSdResponderContext c;memset(&c,0xa5,sizeof(c));c.numServices=0;char a[34];memset(a,'x',33);a[33]=0;
 assert(dnsSdResponderRegisterService(NULL,0,NULL,NULL,0,0,0,NULL)==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderUnregisterService(NULL,0)==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderRegisterService(&c,0,"","",0,0,0,"")==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderUnregisterService(&c,0)==ERROR_INVALID_PARAMETER);early_cases++;
 c.numServices=1;
 assert(dnsSdResponderRegisterService(&c,0,NULL,"",0,0,0,"")==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderRegisterService(&c,0,"",NULL,0,0,0,"")==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderRegisterService(&c,0,"","",0,0,0,NULL)==ERROR_INVALID_PARAMETER);early_cases++;
 assert(dnsSdResponderRegisterService(&c,0,a,"",0,0,0,"")==ERROR_INVALID_LENGTH);early_cases++;
 assert(dnsSdResponderRegisterService(&c,0,"",a,0,0,0,"")==ERROR_INVALID_LENGTH);early_cases++;
}
static void aliases(void)
{
 for(unsigned kind=0;kind<3;kind++){
  DnsSdResponderService s[3];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,1);s[0].instanceName[0]=0;const char*a="N",*b="_s",*t="";if(kind==0)b=s[0].instanceName;if(kind==1){strcpy(s[0].serviceName,"O");a=s[0].serviceName;}if(kind==2){memset(s[0].metadata,0,sizeof(s[0].metadata));memcpy(s[0].metadata,"a;b",4);t=(const char*)s[0].metadata;}
  begin(s,&n);finish(dnsSdResponderRegisterService(&c,0,a,b,1,2,3,t),0);assert(s[0].state==MDNS_STATE_INIT);
  if(kind==0)assert(!strcmp(s[0].instanceName,"N")&&!strcmp(s[0].serviceName,"N"));
  if(kind==1)assert(!strcmp(s[0].instanceName,"O")&&!strcmp(s[0].serviceName,"_s"));
  if(kind==2){const uint8_t expected[]={1,1,1,1,0};assert(s[0].metadataLen==5&&!memcmp(s[0].metadata,expected,5));}
  alias_cases++;
 }
}
static void sparse(void)
{
 DnsSdResponderService s[3];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,1);memset(s,0xa5,sizeof(s));s[0].instanceName[0]=0;DnsSdResponderService before[3];memcpy(before,s,sizeof(s));before[0].instanceName[0]=before[0].serviceName[0]=0;begin(s,&n);finish(dnsSdResponderUnregisterService(&c,0),0);assert(!memcmp(s,before,sizeof(s)));sparse_cases++;
 long page=sysconf(_SC_PAGESIZE);assert(page>0&&(size_t)page>=sizeof(c));DnsSdResponderContext*ro=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(ro!=MAP_FAILED);*ro=c;assert(mprotect(ro,(size_t)page,PROT_READ)==0);begin(s,&n);finish(dnsSdResponderRegisterService(ro,0,"R","_r",4,5,6,"x"),0);assert(munmap(ro,(size_t)page)==0);sparse_cases++;
}
static MdnsMessage retained[32768];
static void limited(unsigned unregister)
{
 struct rlimit lim={33554432,33554432};assert(setrlimit(RLIMIT_AS,&lim)==0);unsigned count=0;for(;count<32768;count++)if(mdnsCreateMessage(&retained[count],FALSE)!=NO_ERROR)break;assert(count>0&&count<32768);
 DnsSdResponderService s[3];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,1);c.interface=NULL;begin(s,&n);error_t e=unregister?dnsSdResponderUnregisterService(&c,0):dnsSdResponderRegisterService(&c,0,"N","_n",1,2,3,"");assert(e==NO_ERROR&&goodbye_result==ERROR_OUT_OF_RESOURCES&&creates==1&&create_result==ERROR_OUT_OF_RESOURCES&&!sends&&!deletes&&!frees&&!sets&&!udps&&locks==1&&unlocks==1&&acquires==1&&releases==1&&!strcmp(events,"KAGCRB"));if(unregister)assert(!s[0].instanceName[0]&&!s[0].serviceName[0]);else assert(!strcmp(s[0].instanceName,"N")&&s[0].state==MDNS_STATE_INIT);active=0;for(unsigned k=0;k<count;k++)mdnsDeleteMessage(&retained[k]);printf("LIMIT=33554432 RETAINED=%u REGISTER=%u UNREGISTER=%u IGNORED_OUT_OF_RESOURCES=1\n",count,!unregister,unregister);
}
int main(int argc,char**argv)
{
 setvbuf(stdout,NULL,_IONBF,0);assert(argc==2);unsigned mode=(unsigned)strtoul(argv[1],NULL,10);if(mode>=100){assert(mode<=101);limited(mode-100);return 0;}
 if(mode==0){matrix();early();aliases();sparse();printf("POSITIVE=%u REGISTER_MATRIX=810 UNREGISTER_MATRIX=30 EARLY=%u ALIASES=%u SPARSE=%u REJECTED_GOODBYE=%u RECORDS=%u\n",positives,early_cases,alias_cases,sparse_cases,errors,records);return 0;}
 DnsSdResponderService s[3];DnsSdResponderContext c;MdnsResponderContext m;NetInterface i;NetContext n;setup(s,&c,&m,&i,&n,1);s[0].instanceName[0]=0;begin(s,&n);
 if(mode==1){c.netContext=NULL;network=NULL;dnsSdResponderUnregisterService(&c,0);}
 if(mode==2){void*p=malloc(1);assert(p);dnsSdResponderUnregisterService(p,0);}
 if(mode==3){void*p=malloc(1);assert(p);c.services=p;tracked=p;dnsSdResponderUnregisterService(&c,0);}
 if(mode==4){long page=sysconf(_SC_PAGESIZE);assert(page>0&&(size_t)page>=sizeof(s[0]));DnsSdResponderService*p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);*p=s[0];c.services=p;tracked=p;assert(mprotect(p,(size_t)page,PROT_READ)==0);dnsSdResponderUnregisterService(&c,0);}
 if(mode==5){s[0].instanceName[0]='O';s[0].context=NULL;dnsSdResponderUnregisterService(&c,0);}
 if(mode==6){char*p=malloc(1);assert(p);*p='x';dnsSdResponderRegisterService(&c,0,"N","_n",1,2,3,p);}
 if(mode==7){memcpy(s[0].instanceName,"ab",3);s[0].serviceName[0]=0;dnsSdResponderRegisterService(&c,0,s[0].instanceName+1,"_n",1,2,3,"");}
 if(mode==8){memcpy(s[0].metadata,"abcd",5);dnsSdResponderRegisterService(&c,0,"N","_n",1,2,3,(const char*)s[0].metadata);}
 if(mode==9){s[0].instanceName[0]='O';i.linkState=TRUE;i.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;i.ipv4Context.addrList[0].addr=IPV4_ADDR(192,0,2,1);i.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,255,255,0);dnsSdResponderUnregisterService(&c,0);}
 if(mode==10)__wrap_ipSendDatagram(NULL,NULL,NULL,0,NULL);
 if(mode==11){s[0].instanceName[0]='O';strcpy(s[0].serviceName,".");expected_partial_answers=0;error_t e=dnsSdResponderUnregisterService(&c,0);finish(e,3);fputs("FALSE_PROPAGATES_GOODBYE_ERROR\n",stderr);assert(e==ERROR_INVALID_NAME);}
 if(mode==12){finish(dnsSdResponderRegisterService(&c,0,"N","_n",1,2,3,"a;"),0);fputs("FALSE_NO_EMPTY_TRAILING_ITEM\n",stderr);assert(s[0].metadataLen==2);}
 if(mode==13){finish(dnsSdResponderRegisterService(&c,0,"N","_n",1,2,3,""),0);fputs("FALSE_STATE_PRESERVATION\n",stderr);assert(s[0].state==MDNS_STATE_PROBING);}
 if(mode==14){finish(dnsSdResponderUnregisterService(&c,0),0);fputs("FALSE_FULL_SLOT_ERASURE\n",stderr);assert(s[0].port==0);}
 if(mode==15){DnsSdResponderService*p=malloc(sizeof(s[0]));assert(p);*p=s[0];volatile uintptr_t dead=(uintptr_t)p;free(p);c.services=(DnsSdResponderService*)dead;tracked=c.services;dnsSdResponderUnregisterService(&c,0);}
 fputs("CONTROL_RETURNED\n",stderr);return 99;
}
