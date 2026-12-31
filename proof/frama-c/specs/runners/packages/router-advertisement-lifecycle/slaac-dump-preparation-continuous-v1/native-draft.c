/* Unexecuted successor fixture. Exact enabled/native profile precedes use. */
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
   if(strcmp(argv[1],"dump")==0)
   {
      slaacDumpConfig(&c);
      assert(!ferror(stderr));
      puts("DUMP primary=1");
   }
   else if(strcmp(argv[1],"repeat")==0)
   {
      slaacDumpConfig(&c);
      slaacDumpConfig(&c);
      assert(!ferror(stderr));
      puts("REPEAT primary=2");
   }
   else if(strcmp(argv[1],"error")==0)
   {
      assert(freopen("/dev/full","w",stderr)!=NULL);
      assert(setvbuf(stderr,NULL,_IONBF,0)==0);
      slaacDumpConfig(&c);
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
