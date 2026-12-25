#ifndef PROOF_NIC_LOGICAL_CONTRACTS_H
#define PROOF_NIC_LOGICAL_CONTRACTS_H
#include "core/net.h"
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
