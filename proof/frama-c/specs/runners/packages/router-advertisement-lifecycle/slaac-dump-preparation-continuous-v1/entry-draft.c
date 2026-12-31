/* Preparation only: enabled trace profile and actual merged clauses must be
 * checked before any substantive execution. No bytewise whole-object init. */
#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6.h"

static void dumpInputs(NetInterface *interface, unsigned omitted)
{
   unsigned i, j;
   for(i = 0; i < IPV6_ADDR_LIST_SIZE; i++)
      for(j = 0; j < 8; j++)
         if(!(omitted == 1 && i == 0 && j == 7))
            interface->ipv6Context.addrList[i].addr.w[j] = 0;
   for(i = 0; i < IPV6_PREFIX_LIST_SIZE; i++)
   {
      for(j = 0; j < 8; j++)
         interface->ipv6Context.prefixList[i].prefix.w[j] = 0;
      if(!(omitted == 2 && i == 0))
         interface->ipv6Context.prefixList[i].prefixLen = 64;
   }
   for(i = 0; i < IPV6_ROUTER_LIST_SIZE; i++)
      for(j = 0; j < 8; j++)
         interface->ipv6Context.routerList[i].addr.w[j] = 0;
   for(i = 0; i < IPV6_DNS_SERVER_LIST_SIZE; i++)
      for(j = 0; j < 8; j++)
         interface->ipv6Context.dnsServerList[i].w[j] = 0;
   if(omitted != 3)
      interface->ipv6Context.linkMtu = 1280;
}

void proofDump(void)
{
   NetInterface interface;
   SlaacContext context;
   dumpInputs(&interface, 0);
   context.interface = &interface;
   slaacDumpConfig(&context);
}

void proofDumpNull(void) { slaacDumpConfig(NULL); }

void proofDumpMissingInterface(void)
{
   SlaacContext context;
   slaacDumpConfig(&context);
}

void proofDumpMissingAddress(void)
{
   NetInterface interface;
   SlaacContext context;
   dumpInputs(&interface, 1);
   context.interface = &interface;
   slaacDumpConfig(&context);
}

void proofDumpMissingPrefixLength(void)
{
   NetInterface interface;
   SlaacContext context;
   dumpInputs(&interface, 2);
   context.interface = &interface;
   slaacDumpConfig(&context);
}

void proofDumpMissingMtu(void)
{
   NetInterface interface;
   SlaacContext context;
   dumpInputs(&interface, 3);
   context.interface = &interface;
   slaacDumpConfig(&context);
}

/*@ ensures false_control: \false; */
void proofDumpFalse(void)
{
   NetInterface interface;
   SlaacContext context;
   dumpInputs(&interface, 0);
   context.interface = &interface;
   slaacDumpConfig(&context);
}

void proofFormatter(void)
{
   Ipv6Addr address = {0};
   char_t text[40];
   (void) ipv6AddrToString(&address, text);
   (void) ipv6AddrToString(&address, NULL);
}

/*@ ensures false_control: \false; */
void proofFormatterFalse(void)
{
   Ipv6Addr address = {0};
   (void) ipv6AddrToString(&address, NULL);
}
