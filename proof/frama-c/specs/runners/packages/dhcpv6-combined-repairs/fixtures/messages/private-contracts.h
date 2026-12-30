#define TRACE_LEVEL DHCPV6_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "ipv6/ipv6.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/ndp.h"
#include "dhcpv6/dhcpv6_client.h"
#include "dhcpv6/dhcpv6_client_fsm.h"
#include "dhcpv6/dhcpv6_client_misc.h"
#include "dhcpv6/dhcpv6_common.h"
#include "dhcpv6/dhcpv6_debug.h"
#include "dns/dns_common.h"
#include "date_time.h"
#include "debug.h"


#include "core/nic.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/ipv6_multicast.h"
#if (DHCPV6_CLIENT_ADDR_LIST_SIZE != 2 || IPV6_ADDR_LIST_SIZE != 3)
#error measured two entry profile required
#endif
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientProcessMessage(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, const UdpHeader *udpHeader,
   const NetBuffer *buffer, size_t offset, const NetRxAncillary *ancillary,
   void *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientParseAdvertise(Dhcpv6ClientContext *context,
   const Dhcpv6Message *message, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientParseReply(Dhcpv6ClientContext *context,
   const Dhcpv6Message *message, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
bool_t dhcpv6ClientCheckServerId(Dhcpv6ClientContext *context,
   Dhcpv6Option *serverIdOption);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientChangeState(Dhcpv6ClientContext *context,
   Dhcpv6State newState, systime_t delay);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6ClientParseIaNaOption(Dhcpv6ClientContext *context,
   const Dhcpv6Option *option);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6ClientParseIaAddrOption(Dhcpv6ClientContext *context,
   const Dhcpv6Option *option);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientAddAddr(Dhcpv6ClientContext *context, const Ipv6Addr *addr,
   uint32_t validLifetime, uint32_t preferredLifetime);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientRemoveAddr(Dhcpv6ClientContext *context, const Ipv6Addr *addr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6ClientFlushAddrList(Dhcpv6ClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
Dhcpv6Option *dhcpv6GetOption(const uint8_t *options,
   size_t optionsLength, uint16_t optionCode);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
Dhcpv6StatusCode dhcpv6GetStatusCode(const uint8_t *options, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6AddAddr(NetInterface *interface, const Ipv6Addr *addr,
   uint32_t validLifetime, uint32_t preferredLifetime);
/*@
   requires \valid_read(interface);
   requires \valid_read(addr);
   requires \initialized(addr->b + (0 .. 15));
   requires \forall integer k; 0 <= k < IPV6_ADDR_LIST_SIZE ==> \initialized(&interface->ipv6Context.addrList[k].state);
   requires \forall integer k; 0 <= k < IPV6_ADDR_LIST_SIZE ==> \initialized(interface->ipv6Context.addrList[k].addr.b + (0 .. 15));
   terminates \true;
   assigns \nothing;
*/
Ipv6AddrState ipv6GetAddrState(NetInterface *interface, const Ipv6Addr *addr);
/*@
   requires \valid(interface);
   requires \forall integer k; 0 <= k < IPV6_ADDR_LIST_SIZE ==> \initialized(&interface->ipv6Context.addrList[k].validLifetime);
   requires \forall integer k; 0 <= k < IPV6_ADDR_LIST_SIZE ==> \initialized(&interface->ipv6Context.addrList[k].permanent);
   requires \valid_read(addr);
   requires \initialized(addr->b + (0 .. 15));
   requires \forall integer k; 0 <= k < IPV6_ADDR_LIST_SIZE ==> \initialized(interface->ipv6Context.addrList[k].addr.b + (0 .. 15));
   terminates \true;
*/
void ipv6RemoveAddr(NetInterface *interface, const Ipv6Addr *addr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv6SetAddr(NetInterface *interface, uint_t index,
   const Ipv6Addr *addr, Ipv6AddrState state, systime_t validLifetime,
   systime_t preferredLifetime, bool_t permanent);
/*@
   requires \valid_read(entry);
   requires \initialized(&entry->state);
   requires newState != entry->state ==> \valid(&entry->state);
   terminates \true;
   exits \false;
   assigns (&entry->state)[0 .. (newState != entry->state ? 0 : -1)] \from newState,indirect:entry,indirect:entry->state;
   ensures entry->state == newState;
   ensures \initialized(&entry->state);
*/
void ipv6ChangeAddrState(Ipv6AddrEntry *entry, Ipv6AddrState newState);
/*@
   requires \initialized(IPV6_SOLICITED_NODE_ADDR_PREFIX.b + (0 .. 15));
   requires \separated(solicitedNodeAddr + (..), &IPV6_SOLICITED_NODE_ADDR_PREFIX);
   requires \valid_read(ipAddr);
   requires \initialized(ipAddr->b + (0 .. 15));
   requires \valid(solicitedNodeAddr);
   terminates \true;
   exits \false;
   assigns solicitedNodeAddr->b[0 .. 15];
   ensures \result == NO_ERROR ==> \initialized(solicitedNodeAddr->b + (0 .. 15));
*/
error_t ipv6ComputeSolicitedNodeAddr(const Ipv6Addr *ipAddr,
   Ipv6Addr *solicitedNodeAddr);
/*@
   requires \valid(interface);
   requires \initialized(interface);
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->interfaces);
   requires \initialized(&interface->netContext->numInterfaces);
   requires \valid(interface->netContext->interfaces +
      (0 .. interface->netContext->numInterfaces - 1));
   requires \initialized(interface->netContext->interfaces +
      (0 .. interface->netContext->numInterfaces - 1));
   requires interface->netContext->numInterfaces == 0 ||
      nicParentChain(interface, interface->netContext->interfaces,
         interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces == 0 ||
      nicParentPointersSafe(interface);
#endif
   terminates \true;
   exits \false;
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   assigns \result \from interface, interface->netContext,
      interface->netContext->numInterfaces, interface->netContext->interfaces,
      interface->netContext->interfaces[0 .. interface->netContext->numInterfaces - 1].parent,
      interface->netContext->interfaces[0 .. interface->netContext->numInterfaces - 1].nicDriver;
   ensures interface->netContext->numInterfaces == 0 ==> \result == interface;
   ensures interface->netContext->numInterfaces > 0 ==>
      (\exists integer k; 0 <= k < interface->netContext->numInterfaces &&
         \result == interface->netContext->interfaces + k);
#else
   assigns \result \from interface;
   ensures \result == interface;
#endif
   ensures \valid(\result);
   ensures \initialized(\result);
*/
NetInterface *nicGetPhysicalInterface(NetInterface *interface);
/*@
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
void netLock(NetContext *context);
/*@
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
void netUnlock(NetContext *context);
/*@
   requires \valid_read(&buffer->chunkCount);
   requires \initialized(&buffer->chunkCount);
   requires \valid_read(buffer->chunk + (0 .. buffer->chunkCount-1));
   requires \forall integer k; 0 <= k < buffer->chunkCount ==> \initialized(&buffer->chunk[k].length);
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,buffer->chunk[0 .. buffer->chunkCount-1].length,
      indirect:buffer,indirect:buffer->chunkCount;
   ensures \result == netBufferLengthSum(&buffer->chunk[0],buffer->chunkCount);
   ensures 0 <= \result <= 65535 * (integer)buffer->chunkCount;
*/
size_t netBufferGetLength(const NetBuffer *buffer);
/*@
   requires \valid_read(&buffer->chunkCount);
   requires \initialized(&buffer->chunkCount);
   requires netBufferChunkMetadataReadable(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunkMetadataInitialized(&buffer->chunk[0], buffer->chunkCount);
   requires offset <= SIZE_MAX-length;
   requires netBufferChunksReadable(&buffer->chunk[0], buffer->chunkCount);
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,
      buffer->chunk[0 .. buffer->chunkCount - 1].length,
      buffer->chunk[0 .. buffer->chunkCount - 1].address,
      offset, length, indirect:buffer;
   ensures \result != \null ==> \valid_read((uint8_t *)\result + (0 .. length-1));
   ensures netBufferChunksWritable(&buffer->chunk[0], buffer->chunkCount) ==>
    (\result == \null || \valid((uint8_t *)\result + (0 .. length-1)));
   ensures netBufferChunksInitialized(&buffer->chunk[0], buffer->chunkCount) ==>
    (\result == \null || \initialized((uint8_t *)\result + (0 .. length-1)));
   ensures \result == \null ||
      netBufferContainsRange(&buffer->chunk[0], buffer->chunkCount, \result, length);
   ensures empty: buffer->chunkCount==0 ==> \result==\null;
   ensures first_chunk: buffer->chunkCount>0 && \old(offset)<buffer->chunk[0].length ==>
      (uint8_t *)\result==(\old(offset)+length<=buffer->chunk[0].length ? (uint8_t *)buffer->chunk[0].address+\old(offset) : (uint8_t *)\null);
*/
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length);
/*@
   terminates \true;
   exits \false;
   assigns \result \from value;
   ensures \result == (uint16_t) SWAPINT16(value);
*/
uint16_t swapInt16(uint16_t value);
/*@
   terminates \true;
   exits \false;
   assigns \result \from value;
   ensures \result == (uint32_t) SWAPINT32(value);
*/
uint32_t swapInt32(uint32_t value);

systime_t osGetSystemTime(void);

void osAcquireMutex(OsMutex *mutex);

void osReleaseMutex(OsMutex *mutex);
