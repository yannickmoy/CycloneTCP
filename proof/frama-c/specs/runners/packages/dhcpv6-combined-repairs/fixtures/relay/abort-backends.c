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

#include <stdio.h>
#include <stdlib.h>
uint16_t tcpGetDynamicPort(NetContext *context)
{ fprintf(stderr,"EXCLUDED_BACKEND tcpGetDynamicPort\n"); abort(); }
error_t tcpConnect(Socket *socket, const IpAddr *remoteIpAddr,
   uint16_t remotePort)
{ fprintf(stderr,"EXCLUDED_BACKEND tcpConnect\n"); abort(); }
error_t tcpAbort(Socket *socket)
{ fprintf(stderr,"EXCLUDED_BACKEND tcpAbort\n"); abort(); }
void tcpChangeState(Socket *socket, TcpState newState)
{ fprintf(stderr,"EXCLUDED_BACKEND tcpChangeState\n"); abort(); }
void tcpDeleteControlBlock(Socket *socket)
{ fprintf(stderr,"EXCLUDED_BACKEND tcpDeleteControlBlock\n"); abort(); }
void ipv4UpdateMulticastFilter(NetInterface *interface, Ipv4Addr groupAddr)
{ fprintf(stderr,"EXCLUDED_BACKEND ipv4UpdateMulticastFilter\n"); abort(); }
void ipv6UpdateMulticastFilter(NetInterface *interface,
   const Ipv6Addr *groupAddr)
{ fprintf(stderr,"EXCLUDED_BACKEND ipv6UpdateMulticastFilter\n"); abort(); }
void netBufferFree(NetBuffer *buffer)
{ fprintf(stderr,"EXCLUDED_BACKEND netBufferFree\n"); abort(); }
void dhcpv6RelayTask(Dhcpv6RelayContext *context)
{ fprintf(stderr,"EXCLUDED_BACKEND dhcpv6RelayTask\n"); abort(); }
