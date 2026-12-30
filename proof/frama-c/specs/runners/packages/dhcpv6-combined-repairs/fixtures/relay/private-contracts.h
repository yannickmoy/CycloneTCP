#define TRACE_LEVEL DHCPV6_TRACE_LEVEL
#include "core/net.h"
#include "core/socket.h"
#include "core/socket_misc.h"
#include "core/raw_socket.h"
#include "core/net_misc.h"
#include "core/udp.h"
#include "core/tcp.h"
#include "core/tcp_misc.h"
#include "ipv4/ipv4_multicast.h"
#include "ipv4/ipv4_misc.h"
#include "ipv6/ipv6_multicast.h"
#include "ipv6/ipv6_misc.h"
#include "dhcpv6/dhcpv6_relay.h"
#include "dhcpv6/dhcpv6_relay_misc.h"
#include "dhcpv6/dhcpv6_common.h"
#include "debug.h"
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayOpenClientSocket(Dhcpv6RelayContext *context, uint_t index);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayOpenServerSocket(Dhcpv6RelayContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayStart(Dhcpv6RelayContext *context);
/*@
   requires writable_settings: \valid(settings);
   requires representable_count: DHCPV6_RELAY_MAX_CLIENT_INTERFACES <= UINT_MAX;
   terminates \true;
   exits \false;
   assigns settings->task \from OS_TASK_DEFAULT_PARAMS,indirect:settings;
   assigns settings->serverInterface,settings->numClientInterfaces,settings->clientInterfaces[0 .. DHCPV6_RELAY_MAX_CLIENT_INTERFACES - 1] \from indirect:settings;
   assigns settings->serverIpAddr \from DHCPV6_ALL_SERVERS_ADDR,indirect:settings;
   ensures settings->task.stackSize==DHCPV6_RELAY_STACK_SIZE;
   ensures settings->task.priority==DHCPV6_RELAY_PRIORITY;
   ensures \initialized(&settings->task.stackSize) && \initialized(&settings->task.priority);
   ensures settings->serverInterface==\null;
   ensures \initialized(&settings->serverInterface);
   ensures settings->numClientInterfaces==0;
   ensures \initialized(&settings->numClientInterfaces);
   ensures \forall integer k; 0 <= k < DHCPV6_RELAY_MAX_CLIENT_INTERFACES ==> settings->clientInterfaces[k]==\null;
   ensures \initialized(&settings->clientInterfaces[0 .. DHCPV6_RELAY_MAX_CLIENT_INTERFACES - 1]);
   ensures settings->serverIpAddr==DHCPV6_ALL_SERVERS_ADDR;
   ensures \initialized(&settings->serverIpAddr);
*/
void dhcpv6RelayGetDefaultSettings(Dhcpv6RelaySettings *settings);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayInit(Dhcpv6RelayContext *context,
   const Dhcpv6RelaySettings *settings);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayStop(Dhcpv6RelayContext *context);
/*@
#if defined(_OS_PORT_NONE_H)
   requires context==\null || \valid((char *)context+(0..sizeof(*context)-1));
   terminates \true;
   exits \false;
   behavior absent:
      assumes context==\null;
      assigns \nothing;
   behavior present:
      assumes context!=\null;
      assigns ((char *)context)[0..sizeof(*context)-1] \from indirect:context;
      ensures \initialized((char *)context+(0..sizeof(*context)-1));
      ensures \forall integer k;0<=k<sizeof(*context) ==> ((char *)context)[k]==0;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
void dhcpv6RelayDeinit(Dhcpv6RelayContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
Socket *socketOpenEx(NetContext *context, uint_t type, uint_t protocol);
/*@
   requires socket: socket == \null || \valid(socket);
   requires interface_pointer: interface == \null || \object_pointer(interface);
   assigns socket->interface;
   ensures status: \result == ERROR_INVALID_PARAMETER || \result == NO_ERROR;
*/
error_t socketSetInterface(Socket *socket, NetInterface *interface);
/*@
   requires socket == \null || localIpAddr == \null || \valid(socket);
   requires socket != \null && localIpAddr != \null ==> \initialized(&socket->type);
   requires socket != \null && localIpAddr != \null &&
      (socket->type == SOCKET_TYPE_STREAM || socket->type == SOCKET_TYPE_DGRAM ||
       socket->type == SOCKET_TYPE_RAW_IP) ==>
      \valid_read(localIpAddr) && \initialized(localIpAddr);
   //C aggregate assignment allows exact self-copy, but not partial overlap.
   requires socket != \null && localIpAddr != \null ==>
      localIpAddr == &socket->localIpAddr || \separated(socket, localIpAddr);
   terminates \true;
   exits \false;
   assigns socket->localIpAddr, socket->localPort;
   ensures \result == NO_ERROR ==> \initialized(&socket->localIpAddr) &&
      \initialized(&socket->localPort);
*/
error_t socketBind(Socket *socket, const IpAddr *localIpAddr,
   uint16_t localPort);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t socketConnect(Socket *socket, const IpAddr *remoteIpAddr,
   uint16_t remotePort);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t socketJoinMulticastGroup(Socket *socket, const IpAddr *groupAddr);
/*@
   requires socket: socket == \null || \valid(socket);
   requires initialized: socket != \null ==> \initialized(&socket->netContext);
   requires context: socket != \null ==> \valid(socket->netContext);
   assigns socket->ttl;
   ensures status: \result == ERROR_INVALID_PARAMETER || \result == NO_ERROR;
*/
error_t socketSetTtl(Socket *socket, uint8_t ttl);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void socketClose(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t socketInit(NetContext *context);

Socket *socketAllocate(NetContext *context, uint_t type, uint_t protocol);

SocketMulticastGroup *socketFindMulticastGroupEntry(Socket *socket,
   const IpAddr *groupAddr);
/*@
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   requires \valid(socket);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(&socket->multicastGroups[k].addr.length);
   requires (\exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0) ==>
      \valid_read(groupAddr) && \initialized(groupAddr);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0 &&
      (\forall integer j; 0 <= j < k ==> socket->multicastGroups[j].addr.length != 0) ==>
      (groupAddr == &socket->multicastGroups[k].addr || \separated(groupAddr, &socket->multicastGroups[k].addr));
#endif
   terminates \true;
   exits \false;
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   ensures (\result == \null) <==> (\forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==> \old(socket->multicastGroups[k].addr.length) != 0);
   ensures \result != \null ==> (\exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && \result == &socket->multicastGroups[k] &&
      \old(socket->multicastGroups[k].addr.length) == 0 && (\forall integer j; 0 <= j < k ==> \old(socket->multicastGroups[j].addr.length) != 0));
   ensures \result != \null ==> \result->addr == \old(*groupAddr);
   ensures \result != \null ==> \initialized(&\result->addr);
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   ensures \result != \null ==> \result->filterMode == IP_FILTER_MODE_EXCLUDE && \result->numSources == 0;
   ensures \result != \null ==> \initialized(&\result->filterMode) && \initialized(&\result->numSources);
#endif
   behavior full:
      assumes \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==> socket->multicastGroups[k].addr.length != 0;
      assigns \result \from indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
   behavior available:
      assumes \exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0;
      assigns \result \from socket, socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr
         \from *groupAddr, socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr,
         indirect:groupAddr, indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].filterMode
         \from socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].filterMode,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].numSources
         \from socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].numSources,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
#endif
   complete behaviors;
   disjoint behaviors;
#else
   assigns \result \from \nothing;
   ensures \result == \null;
#endif
*/
SocketMulticastGroup *socketCreateMulticastGroupEntry(Socket *socket,
   const IpAddr *groupAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint16_t udpGetDynamicPort(NetContext *context);
/*@
   requires \valid_read(context);
   requires \forall integer j; 0 <= j < SOCKET_MAX_COUNT ==> \initialized(&context->socketTable[j].type);
   requires \forall integer j; 0 <= j < SOCKET_MAX_COUNT && context->socketTable[j].type == SOCKET_TYPE_DGRAM ==> \initialized(&context->socketTable[j].localPort);
   requires \forall integer j; 0 <= j < UDP_CALLBACK_TABLE_SIZE ==> \initialized(&context->udpCallbackTable[j].callback);
   requires \forall integer j; 0 <= j < UDP_CALLBACK_TABLE_SIZE && context->udpCallbackTable[j].callback != \null ==> \initialized(&context->udpCallbackTable[j].port);
   terminates \true;
   exits \false;
   assigns \result \from indirect:context, indirect:port,
      indirect:context->socketTable[0 .. SOCKET_MAX_COUNT-1].type,
      indirect:context->socketTable[0 .. SOCKET_MAX_COUNT-1].localPort,
      indirect:context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].callback,
      indirect:context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].port;
   ensures \result == FALSE || \result == TRUE;
   ensures (\result != FALSE) <==> ((\exists integer j; 0 <= j < SOCKET_MAX_COUNT && context->socketTable[j].type == SOCKET_TYPE_DGRAM && context->socketTable[j].localPort == port) || (\exists integer j; 0 <= j < UDP_CALLBACK_TABLE_SIZE && context->udpCallbackTable[j].callback != \null && context->udpCallbackTable[j].port == port));
*/
bool_t udpIsPortInUse(NetContext *context, uint16_t port);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
Socket *tcpKillOldestConnection(NetContext *context);
/*@
#if (TCP_WINDOW_SCALE_SUPPORT == ENABLED)
   requires \valid_read(&socket->rxBufferSize);
   requires \initialized(&socket->rxBufferSize);
   requires \valid(&socket->rcvWndShift);
#endif
   terminates \true;
   exits \false;
#if (TCP_WINDOW_SCALE_SUPPORT == ENABLED)
   assigns socket->rcvWndShift \from socket->rxBufferSize,indirect:socket->rxBufferSize,indirect:socket;
   ensures 0 <= socket->rcvWndShift <= 16;
   ensures ((uint32_t)\old(socket->rxBufferSize) >> socket->rcvWndShift) <= UINT16_MAX;
   ensures socket->rcvWndShift > 0 ==> ((uint32_t)\old(socket->rxBufferSize) >> (socket->rcvWndShift-1)) > UINT16_MAX;
   ensures \initialized(&socket->rcvWndShift);
#else
   assigns \nothing;
#endif
*/
void tcpComputeWindowScaleFactor(Socket *socket);
/*@
   requires \valid_read(ipAddr);
   requires \initialized(&ipAddr->length);
   requires ipAddr->length == sizeof(Ipv4Addr) ==> \initialized(&ipAddr->ipv4Addr);
   requires ipAddr->length == sizeof(Ipv6Addr) ==> \initialized(ipAddr->ipv6Addr.b + (0 .. 15));
   assigns \nothing;
*/
bool_t ipIsMulticastAddr(const IpAddr *ipAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipUpdateMulticastFilter(NetContext *context, NetInterface *interface,
   const IpAddr *groupAddr);
/*@
   requires \valid_read(ipAddr1) && \valid_read(ipAddr2);
   requires \initialized(&ipAddr1->length) && \initialized(&ipAddr2->length);
#if (IPV4_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr) ==>
      \initialized(&ipAddr1->ipv4Addr) && \initialized(&ipAddr2->ipv4Addr);
#endif
#if (IPV6_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr) ==>
      \initialized(ipAddr1->ipv6Addr.b + (0 .. 15)) &&
      \initialized(ipAddr2->ipv6Addr.b + (0 .. 15));
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t ipCompAddr(const IpAddr *ipAddr1, const IpAddr *ipAddr2);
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
   requires \valid(context);
   requires \initialized(context->randState.s + (0 .. 35));
   requires \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. 35], \result
      \from context->randState.s[0 .. 35], context->entropy, indirect:context;
   ensures \initialized(context->randState.s + (0 .. 35));
*/
uint32_t netGenerateRand(NetContext *context);
/*@
   requires max > min ==> \valid(context);
   requires max > min ==> \initialized(context->randState.s + (0 .. 35));
   requires max > min ==> \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. (max > min ? 35 : -1)], \result
      \from min, max, context->randState.s[0 .. (max > min ? 35 : -1)],
         (&context->entropy)[0 .. (max > min ? 0 : -1)], indirect:context, indirect:min, indirect:max;
   ensures max <= min ==> \result == min;
   ensures max > min ==> min <= \result <= max;
   ensures max > min ==> \initialized(context->randState.s + (0 .. 35));
*/
uint32_t netGenerateRandRange(NetContext *context, uint32_t min, uint32_t max);

void osAcquireMutex(OsMutex *mutex);

void osReleaseMutex(OsMutex *mutex);

systime_t osGetSystemTime(void);

OsTaskId osCreateTask(const char_t *name, OsTaskCode taskCode, void *arg,
   const OsTaskParameters *params);

bool_t osCreateEvent(OsEvent *event);

void osDeleteEvent(OsEvent *event);
/*@
   requires \valid(state);
   requires \initialized(state->s + (0 .. 35));
   terminates \true;
   exits \false;
   assigns state->s[0 .. 35], \result \from state->s[0 .. 35], indirect:state;
   ensures \initialized(state->s + (0 .. 35));
   ensures \result <= 1;
*/
uint32_t netGenerateRandBit(NetRandState *state);
