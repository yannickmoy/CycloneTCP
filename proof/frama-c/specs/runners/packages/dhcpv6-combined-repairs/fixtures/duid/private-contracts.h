#define TRACE_LEVEL DHCPV6_TRACE_LEVEL
#include "core/net.h"
#include "core/nic.h"
#include "dhcpv6/dhcpv6_client.h"
#include "dhcpv6/dhcpv6_client_misc.h"
#include "debug.h"
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6ClientGenerateDuid(Dhcpv6ClientContext *context);
#if ETH_SUPPORT == ENABLED
/*@
#if (ETH_VLAN_SUPPORT == ENABLED)
   requires \valid_read(&interface->netContext);
   requires \initialized(&interface->netContext);
   requires \valid_read(&interface->netContext->numInterfaces);
   requires \initialized(&interface->netContext->numInterfaces);
   requires \forall NetInterface *node; \forall integer k;
      0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) ==>
      \valid_read((char *)&node->macAddr+(0..5)) &&
      \initialized((char *)&node->macAddr+(0..5));
   requires \forall NetInterface *node; \forall integer k;
      0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) && nicLogicalZero(node) ==>
      \valid_read(&node->parent) && \initialized(&node->parent) &&
      (node->parent==\null || \object_pointer(node->parent));
   terminates \true;
   exits \false;
   assigns \result;
   ensures \exists integer k; 0<=k<=\old(interface->netContext->numInterfaces) &&
      nicLogicalReached{Pre}(\old(interface),\result,k);
   ensures \old(interface->netContext->numInterfaces)==0 ==> \result==\old(interface);
#else
   terminates \true;
   exits \false;
   assigns \result \from interface;
   ensures \result==interface;
#endif
*/
NetInterface *nicGetLogicalInterface(NetInterface *interface);
#endif
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6ClientInit(Dhcpv6ClientContext *context,
   const Dhcpv6ClientSettings *settings);

void netLock(NetContext *context);

void netUnlock(NetContext *context);

void osAcquireMutex(OsMutex *mutex);

void osReleaseMutex(OsMutex *mutex);
