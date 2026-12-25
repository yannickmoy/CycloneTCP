/* Reviewed declarations after NetInterface and NetContext are complete.
 * Contracts duplicate the actual definitions; both bodies are replayed. */
#ifndef PROOF_IPV4_HOST_SETTERS_CONTRACTS_H
#define PROOF_IPV4_HOST_SETTERS_CONTRACTS_H
#include "core/net.h"

/*@
#if defined(_OS_PORT_NONE_H) && (MDNS_RESPONDER_SUPPORT == DISABLED)
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid_read(&interface->netContext);
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \initialized(&interface->netContext);
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid_read(interface->netContext);
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[0].addr);
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[0].state);
   requires (interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[0].conflict);
   terminates \true;
   exits \false;
   behavior null:
      assumes interface==\null;
      assigns \result \from indirect:interface,indirect:addr;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior multicast:
      assumes interface!=\null && 0<IPV4_ADDR_LIST_SIZE && ipv4IsMulticastAddr(addr);
      assigns \result \from indirect:interface,indirect:addr;
      ensures \result==ERROR_INVALID_ADDRESS;
   behavior updated:
      assumes interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr);
      assigns (&interface->ipv4Context.addrList[0].addr)[0..((interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from addr,indirect:interface,indirect:addr;
      assigns (&interface->ipv4Context.addrList[0].state)[0..((interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from indirect:interface,indirect:addr;
      assigns (&interface->ipv4Context.addrList[0].conflict)[0..((interface!=\null && 0<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from indirect:interface,indirect:addr;
      assigns \result \from indirect:interface,indirect:addr;
      ensures \result==NO_ERROR;
      ensures interface->ipv4Context.addrList[0].addr==addr;
      ensures interface->ipv4Context.addrList[0].conflict==FALSE;
      ensures interface->ipv4Context.addrList[0].state==(addr==IPV4_UNSPECIFIED_ADDR ? IPV4_ADDR_STATE_INVALID : IPV4_ADDR_STATE_VALID);
      ensures \initialized(&interface->ipv4Context.addrList[0].addr) && \initialized(&interface->ipv4Context.addrList[0].state) && \initialized(&interface->ipv4Context.addrList[0].conflict);
   complete behaviors;
   disjoint behaviors;
#else
   //Other RTOS backends and mDNS responder probing remain outside this contract.
   terminates \false;
   exits \true;
#endif
*/
error_t ipv4SetHostAddr(NetInterface *interface, Ipv4Addr addr);

/*@
#if defined(_OS_PORT_NONE_H) && (MDNS_RESPONDER_SUPPORT == DISABLED)
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid_read(&interface->netContext);
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \initialized(&interface->netContext);
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid_read(interface->netContext);
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[index].addr);
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[index].state);
   requires (interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ==> \valid(&interface->ipv4Context.addrList[index].conflict);
   terminates \true;
   exits \false;
   behavior null:
      assumes interface==\null;
      assigns \result \from indirect:interface,indirect:addr,indirect:index;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior bad_index:
      assumes interface!=\null && index>=IPV4_ADDR_LIST_SIZE;
      assigns \result \from indirect:interface,indirect:addr,indirect:index;
      ensures \result==ERROR_OUT_OF_RANGE;
   behavior multicast:
      assumes interface!=\null && index<IPV4_ADDR_LIST_SIZE && ipv4IsMulticastAddr(addr);
      assigns \result \from indirect:interface,indirect:addr,indirect:index;
      ensures \result==ERROR_INVALID_ADDRESS;
   behavior updated:
      assumes interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr);
      assigns (&interface->ipv4Context.addrList[index].addr)[0..((interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from addr,indirect:interface,indirect:addr,indirect:index;
      assigns (&interface->ipv4Context.addrList[index].state)[0..((interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from indirect:interface,indirect:addr,indirect:index;
      assigns (&interface->ipv4Context.addrList[index].conflict)[0..((interface!=\null && index<IPV4_ADDR_LIST_SIZE && !ipv4IsMulticastAddr(addr)) ? 0 : -1)] \from indirect:interface,indirect:addr,indirect:index;
      assigns \result \from indirect:interface,indirect:addr,indirect:index;
      ensures \result==NO_ERROR;
      ensures interface->ipv4Context.addrList[index].addr==addr;
      ensures interface->ipv4Context.addrList[index].conflict==FALSE;
      ensures interface->ipv4Context.addrList[index].state==(addr==IPV4_UNSPECIFIED_ADDR ? IPV4_ADDR_STATE_INVALID : IPV4_ADDR_STATE_VALID);
      ensures \initialized(&interface->ipv4Context.addrList[index].addr) && \initialized(&interface->ipv4Context.addrList[index].state) && \initialized(&interface->ipv4Context.addrList[index].conflict);
   complete behaviors;
   disjoint behaviors;
#else
   //Other RTOS backends and mDNS responder probing remain outside this contract.
   terminates \false;
   exits \true;
#endif
*/
error_t ipv4SetHostAddrEx(NetInterface *interface, uint_t index, Ipv4Addr addr);
#endif
