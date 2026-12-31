/* Finite captured-Linux/UBSan observations; actual bodies and real stdio. */
#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void address(Ipv6Addr *a,unsigned seed)
{
   unsigned j;
   for(j=0;j<8;j++) a->w[j]=htons((uint16_t)(seed==0?0:((j%3)==1?0:seed*257+j*33)));
}
static void reached_fields(NetInterface *i,unsigned seed)
{
   unsigned j;
   for(j=0;j<IPV6_ADDR_LIST_SIZE;j++) address(&i->ipv6Context.addrList[j].addr,seed+j);
   for(j=0;j<IPV6_PREFIX_LIST_SIZE;j++)
   {
      address(&i->ipv6Context.prefixList[j].prefix,seed+j+3);
      i->ipv6Context.prefixList[j].prefixLen=(uint8_t)(seed+j);
   }
   for(j=0;j<IPV6_ROUTER_LIST_SIZE;j++) address(&i->ipv6Context.routerList[j].addr,seed+j+6);
   for(j=0;j<IPV6_DNS_SERVER_LIST_SIZE;j++) address(&i->ipv6Context.dnsServerList[j],seed+j+9);
   i->ipv6Context.linkMtu=(size_t)(1280+seed);
}
static void preserved(const NetInterface *i,unsigned seed)
{
   NetInterface expected;
   unsigned j;
   reached_fields(&expected,seed);
   for(j=0;j<IPV6_ADDR_LIST_SIZE;j++) assert(memcmp(i->ipv6Context.addrList[j].addr.b,expected.ipv6Context.addrList[j].addr.b,16)==0);
   for(j=0;j<IPV6_PREFIX_LIST_SIZE;j++) {
      assert(memcmp(i->ipv6Context.prefixList[j].prefix.b,expected.ipv6Context.prefixList[j].prefix.b,16)==0);
      assert(i->ipv6Context.prefixList[j].prefixLen==expected.ipv6Context.prefixList[j].prefixLen);
   }
   for(j=0;j<IPV6_ROUTER_LIST_SIZE;j++) assert(memcmp(i->ipv6Context.routerList[j].addr.b,expected.ipv6Context.routerList[j].addr.b,16)==0);
   for(j=0;j<IPV6_DNS_SERVER_LIST_SIZE;j++) assert(memcmp(i->ipv6Context.dnsServerList[j].b,expected.ipv6Context.dnsServerList[j].b,16)==0);
   assert(i->ipv6Context.linkMtu==expected.ipv6Context.linkMtu);
}
static void formatCases(void)
{
   static const uint16_t cases[][8]={
      {0,0,0,0,0,0,0,0}, {1,2,3,4,5,6,7,8},
      {0,0,1,2,3,4,5,6}, {1,2,3,4,5,6,0,0},
      {1,0,0,2,0,0,3,4}, {1,0,2,3,4,5,6,7},
      {0x1234,0xabcd,0,0,0,0xface,0x102,0x304},
      {0xffff,0xffff,0xffff,0xffff,0xffff,0xffff,0xffff,0xffff},
      {0,0,0,0,0,0xffff,0xc000,0x201},
      {0,1,0,2,0,3,0,4}
   };
   unsigned k,j;
   for(k=0;k<sizeof(cases)/sizeof(cases[0]);k++) {
      Ipv6Addr a;char text[40];char *p;
      for(j=0;j<8;j++) a.w[j]=htons(cases[k][j]);
      p=ipv6AddrToString(&a,text);assert(p==text);assert(strlen(text)<40);
      p=ipv6AddrToString(&a,NULL);assert(p!=NULL);assert(strcmp(text,p)==0);
      printf("FORMAT %u %s\n",k,text);
   }
}
static const NetInterface readonlyInterface = {.ipv6Context = {.linkMtu = 1280}};
static const SlaacContext readonlyContext = {.interface = (NetInterface *) &readonlyInterface};
int main(int argc,char **argv)
{
   SlaacContext c;
   NetInterface i;
   unsigned seed;
   assert(argc==3);
   seed=(unsigned)strtoul(argv[2],NULL,10);
   /* Deliberately initialize only fields actually read by the enabled dump. */
   reached_fields(&i,seed);
   c.interface=&i;
   if(strcmp(argv[1],"readonly")==0)
   {
      slaacDumpConfig((SlaacContext *) &readonlyContext);
      assert(!ferror(stderr));
      puts("READONLY primary=1");
   }
   else if(strcmp(argv[1],"format-false")==0)
   {
      Ipv6Addr a;
      address(&a,0);
      (void) ipv6AddrToString(&a,NULL);
      assert(!"FALSE_FORMATTER");
   }
   else if(strcmp(argv[1],"format")==0)
   {
      formatCases();
      puts("FORMAT helpers=20");
   }
   else if(strcmp(argv[1],"dump")==0)
   {
      slaacDumpConfig(&c);
      preserved(&i,seed);
      assert(c.interface==&i);
      assert(!ferror(stderr));
      puts("DUMP primary=1");
   }
   else if(strcmp(argv[1],"repeat")==0)
   {
      slaacDumpConfig(&c);
      slaacDumpConfig(&c);
      preserved(&i,seed);
      assert(c.interface==&i);
      assert(!ferror(stderr));
      puts("REPEAT primary=2");
   }
   else if(strcmp(argv[1],"error")==0)
   {
      assert(freopen("/dev/full","w",stderr)!=NULL);
      assert(setvbuf(stderr,NULL,_IONBF,0)==0);
      slaacDumpConfig(&c);
      preserved(&i,seed);
      assert(c.interface==&i);
      assert(ferror(stderr));
      puts("ERROR primary=1 observed_stdio_error=1");
   }
   else if(strcmp(argv[1],"false")==0)
   {
      slaacDumpConfig(&c);
      assert(!"FALSE_DUMP");
   }
   else return 2;
   return 0;
}
