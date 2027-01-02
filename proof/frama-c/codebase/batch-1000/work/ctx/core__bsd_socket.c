// LINK: core/bsd_socket_misc.c core/bsd_socket_options.c ../Common/cpu_endian.c
// EVAX: -eva-split-limit 200 -eva-interprocedural-splits -eva-split-return auto -eva-slevel-function recv:300,recvfrom:300,recvmsg:300,getaddrinfo:300,select:3000
/* The BSD API called with every descriptor, each address, option and control buffer exactly as long as announced (thresholds are multiples of 4, so lengths go by 4),
   arbitrary contents, every option, and any result of the core socket functions. bsd_socket_misc.c and bsd_socket_options.c run as they are. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "core/socket.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
#include "dns/dns_client.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 400))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
static NetContext net; static NetInterface nif, ifs[3];
NetContext *netGetDefaultContext(void) { return &net; }
NetInterface *netGetDefaultInterface(NetContext *context) { return &nif; }
void netLock(NetContext *context) { } void netUnlock(NetContext *context) { }
static void addr(IpAddr *a) { Frama_C_make_unknown((char *) a, sizeof(*a)); a->length = NDET ? 0 : NDET ? sizeof(Ipv4Addr) : sizeof(Ipv6Addr); }
static void sockets(void)
{
   int i; UNK(net.socketTable);
   //@ loop unroll 64;
   for(i = 0; i < SOCKET_MAX_COUNT; i++) { Socket *s = &net.socketTable[i]; s->descriptor = i; s->netContext = &net; s->interface = NDET ? NULL : &nif; addr(&s->localIpAddr); addr(&s->remoteIpAddr); s->userEvent = NULL; }
   net.interfaces = ifs; net.numInterfaces = 3;
}
#define RD(a) { size_t k = (a)->length; }
error_t socketBind(Socket *socket, const IpAddr *localIpAddr, uint16_t localPort) { RD(localIpAddr) return ANYERR; }
error_t socketConnect(Socket *socket, const IpAddr *remoteIpAddr, uint16_t remotePort) { RD(remoteIpAddr) return NDET ? ERROR_TIMEOUT : ANYERR; }
error_t socketListen(Socket *socket, uint_t backlog) { return ANYERR; }
Socket *socketOpen(uint_t type, uint_t protocol) { return NDET ? NULL : &net.socketTable[Frama_C_interval(0, SOCKET_MAX_COUNT - 1)]; }
Socket *socketAccept(Socket *socket, IpAddr *clientIpAddr, uint16_t *clientPort) { if(NDET) return NULL; addr(clientIpAddr); *clientPort = Frama_C_interval(0, 65535); return &net.socketTable[Frama_C_interval(0, SOCKET_MAX_COUNT - 1)]; }
error_t socketShutdown(Socket *socket, uint_t how) { return ANYERR; }
void socketClose(Socket *socket) { }
#define SENT { if(written) *written = length ? Frama_C_unsigned_long_interval(0, length) : 0; return NDET ? ERROR_TIMEOUT : ANYERR; }
error_t socketSend(Socket *socket, const void *data, size_t length, size_t *written, uint_t flags) SENT
error_t socketSendTo(Socket *socket, const IpAddr *destIpAddr, uint16_t destPort, const void *data, size_t length, size_t *written, uint_t flags) { RD(destIpAddr) SENT }
error_t socketSendMsg(Socket *socket, const SocketMsg *message, uint_t flags) { RD(&message->destIpAddr) return ANYERR; }
/* On errors nothing is promised about the outputs, except that socketReceiveMsg resets length first. */
error_t socketReceive(Socket *socket, void *data, size_t size, size_t *received, uint_t flags) { if(NDET) return Frama_C_interval(1, 400); *received = size ? Frama_C_unsigned_long_interval(0, size) : 0; return NO_ERROR; }
error_t socketReceiveFrom(Socket *socket, IpAddr *srcIpAddr, uint16_t *srcPort, void *data, size_t size, size_t *received, uint_t flags) { if(NDET) return Frama_C_interval(1, 400); addr(srcIpAddr); *srcPort = Frama_C_interval(0, 65535); *received = size ? Frama_C_unsigned_long_interval(0, size) : 0; return NO_ERROR; }
error_t socketReceiveMsg(Socket *socket, SocketMsg *message, uint_t flags) { message->length = 0; if(NDET) return Frama_C_interval(1, 400); message->length = message->size ? Frama_C_unsigned_long_interval(0, message->size) : 0; message->interface = &nif; addr(&message->srcIpAddr); addr(&message->destIpAddr); UNK(message->srcPort); UNK(message->tos); UNK(message->ttl); return NO_ERROR; }
void socketRegisterEvents(Socket *socket, OsEvent *event, uint_t eventMask) { socket->eventMask = eventMask; }
void socketUnregisterEvents(Socket *socket) { socket->userEvent = NULL; }
uint_t socketGetEvents(Socket *socket) { return Frama_C_interval(0, 0xFFFF); }
error_t socketSetMulticastSourceFilter(Socket *socket, const IpAddr *groupAddr, IpFilterMode filterMode, const IpAddr *sources, uint_t numSources) { uint_t i; RD(groupAddr)
   //@ loop unroll 16;
   for(i = 0; i < numSources; i++) RD(&sources[i]) return ANYERR; }
error_t socketGetMulticastSourceFilter(Socket *socket, const IpAddr *groupAddr, IpFilterMode *filterMode, IpAddr *sources, uint_t *numSources) { if(NDET) return Frama_C_interval(1, 400); *filterMode = NDET ? IP_FILTER_MODE_INCLUDE : IP_FILTER_MODE_EXCLUDE; *numSources = Frama_C_interval(0, SOCKET_MAX_MULTICAST_SOURCES); Frama_C_make_unknown((char *) sources, SOCKET_MAX_MULTICAST_SOURCES * sizeof(IpAddr)); return NO_ERROR; }
#define GROUP(f) error_t f(Socket *socket, const IpAddr *groupAddr, const IpAddr *srcAddr) { RD(groupAddr) RD(srcAddr) return ANYERR; }
GROUP(socketAddMulticastSource) GROUP(socketBlockMulticastSource) GROUP(socketDropMulticastSource) GROUP(socketUnblockMulticastSource)
error_t socketEnableBroadcast(Socket *socket, bool_t enable) { return ANYERR; } error_t socketEnableKeepAlive(Socket *socket, bool_t enable) { return ANYERR; }
error_t socketJoinMulticastGroup(Socket *socket, const IpAddr *groupAddr) { RD(groupAddr) return ANYERR; } error_t socketLeaveMulticastGroup(Socket *socket, const IpAddr *groupAddr) { RD(groupAddr) return ANYERR; }
error_t socketSetMaxSegmentSize(Socket *socket, size_t mss) { return ANYERR; } error_t socketSetRxBufferSize(Socket *socket, size_t size) { return ANYERR; } error_t socketSetTxBufferSize(Socket *socket, size_t size) { return ANYERR; } error_t socketSetTimeout(Socket *socket, systime_t timeout) { return ANYERR; }
error_t getHostByName(NetInterface *interface, const char_t *name, IpAddr *ipAddr, uint_t flags) { if(NDET) return Frama_C_interval(1, 400); addr(ipAddr); return NO_ERROR; }
error_t ipStringToAddr(const char_t *str, IpAddr *ipAddr) { if(NDET) return Frama_C_interval(1, 400); addr(ipAddr); return NO_ERROR; }
error_t ipv4StringToAddr(const char_t *str, Ipv4Addr *ipAddr) { if(NDET) return Frama_C_interval(1, 400); UNK(*ipAddr); return NO_ERROR; }
error_t ipv6StringToAddr(const char_t *str, Ipv6Addr *ipAddr) { if(NDET) return Frama_C_interval(1, 400); UNK(*ipAddr); return NO_ERROR; }
char_t *ipv4AddrToString(Ipv4Addr ipAddr, char_t *str) { Frama_C_make_unknown(str, 16); str[15] = 0; return str; }
char_t *ipv6AddrToString(const Ipv6Addr *ipAddr, char_t *str) { Frama_C_make_unknown(str, 40); str[39] = 0; return str; }
bool_t osCreateEvent(OsEvent *event) { UNK(*event); return NDET; } void osDeleteEvent(OsEvent *event) { } bool_t osWaitForEvent(OsEvent *event, systime_t timeout) { return NDET; }
static union { ADDRINFO a; uint8_t b[sizeof(ADDRINFO) + sizeof(SOCKADDR_IN6)]; } heap; void *osAllocMem(size_t size) { if(NDET) return NULL; UNK(heap); return &heap; } void osFreeMem(void *p) { }
/* C standard: *endptr points into the string or at its end. */
unsigned long strtoul(const char *nptr, char **endptr, int base) { size_t i = 0; //@ loop unroll 80;
   while(nptr[i] != 0 && NDET) i++; *endptr = (char *) nptr + i; return Frama_C_unsigned_long_interval(0, 0xFFFFFFFFFFFFFFFF); }
static uint32_t am[10]; static uint8_t data[64]; 
#define A(len) ((struct sockaddr *) ((uint8_t *) am + 40 - (len)))
static const int_t SO[][2] = {{SOL_SOCKET, SO_REUSEADDR}, {SOL_SOCKET, SO_BROADCAST}, {SOL_SOCKET, SO_SNDTIMEO}, {SOL_SOCKET, SO_RCVTIMEO}, {SOL_SOCKET, SO_SNDBUF}, {SOL_SOCKET, SO_RCVBUF}, {SOL_SOCKET, SO_KEEPALIVE}, {SOL_SOCKET, SO_NO_CHECK}, {SOL_SOCKET, SO_BINDTODEVICE}, {IPPROTO_IP, IP_TOS}, {IPPROTO_IP, IP_TTL}, {IPPROTO_IP, IP_MULTICAST_IF}, {IPPROTO_IP, IP_MULTICAST_TTL}, {IPPROTO_IP, IP_MULTICAST_LOOP}, {IPPROTO_IP, IP_ADD_MEMBERSHIP}, {IPPROTO_IP, IP_DROP_MEMBERSHIP}, {IPPROTO_IP, IP_BLOCK_SOURCE}, {IPPROTO_IP, IP_UNBLOCK_SOURCE}, {IPPROTO_IP, IP_ADD_SOURCE_MEMBERSHIP}, {IPPROTO_IP, IP_DROP_SOURCE_MEMBERSHIP}, {IPPROTO_IP, MCAST_JOIN_GROUP}, {IPPROTO_IP, MCAST_LEAVE_GROUP}, {IPPROTO_IP, MCAST_BLOCK_SOURCE}, {IPPROTO_IP, MCAST_UNBLOCK_SOURCE}, {IPPROTO_IP, MCAST_JOIN_SOURCE_GROUP}, {IPPROTO_IP, MCAST_LEAVE_SOURCE_GROUP}, {IPPROTO_IP, IP_DONTFRAG}, {IPPROTO_IP, IP_PKTINFO}, {IPPROTO_IP, IP_RECVTOS}, {IPPROTO_IP, IP_RECVTTL}, {IPPROTO_IPV6, IPV6_TCLASS}, {IPPROTO_IPV6, IPV6_UNICAST_HOPS}, {IPPROTO_IPV6, IPV6_MULTICAST_IF}, {IPPROTO_IPV6, IPV6_MULTICAST_HOPS}, {IPPROTO_IPV6, IPV6_MULTICAST_LOOP}, {IPPROTO_IPV6, IPV6_ADD_MEMBERSHIP}, {IPPROTO_IPV6, IPV6_DROP_MEMBERSHIP}, {IPPROTO_IPV6, MCAST_JOIN_GROUP}, {IPPROTO_IPV6, MCAST_LEAVE_GROUP}, {IPPROTO_IPV6, MCAST_BLOCK_SOURCE}, {IPPROTO_IPV6, MCAST_UNBLOCK_SOURCE}, {IPPROTO_IPV6, MCAST_JOIN_SOURCE_GROUP}, {IPPROTO_IPV6, MCAST_LEAVE_SOURCE_GROUP}, {IPPROTO_IPV6, IPV6_V6ONLY}, {IPPROTO_IPV6, IPV6_DONTFRAG}, {IPPROTO_IPV6, IPV6_PKTINFO}, {IPPROTO_IPV6, IPV6_RECVTCLASS}, {IPPROTO_IPV6, IPV6_RECVHOPLIMIT}, {IPPROTO_TCP, TCP_NODELAY}, {IPPROTO_TCP, TCP_MAXSEG}, {IPPROTO_TCP, TCP_KEEPIDLE}, {IPPROTO_TCP, TCP_KEEPINTVL}, {IPPROTO_TCP, TCP_KEEPCNT}}; static const int_t GO[][2] = {{SOL_SOCKET, SO_REUSEADDR}, {SOL_SOCKET, SO_TYPE}, {SOL_SOCKET, SO_ERROR}, {SOL_SOCKET, SO_BROADCAST}, {SOL_SOCKET, SO_SNDTIMEO}, {SOL_SOCKET, SO_RCVTIMEO}, {SOL_SOCKET, SO_SNDBUF}, {SOL_SOCKET, SO_RCVBUF}, {SOL_SOCKET, SO_KEEPALIVE}, {SOL_SOCKET, SO_NO_CHECK}, {IPPROTO_IP, IP_TOS}, {IPPROTO_IP, IP_TTL}, {IPPROTO_IP, IP_MULTICAST_TTL}, {IPPROTO_IP, IP_MULTICAST_LOOP}, {IPPROTO_IP, IP_ADD_MEMBERSHIP}, {IPPROTO_IP, IP_DROP_MEMBERSHIP}, {IPPROTO_IP, IP_BLOCK_SOURCE}, {IPPROTO_IP, IP_UNBLOCK_SOURCE}, {IPPROTO_IP, IP_ADD_SOURCE_MEMBERSHIP}, {IPPROTO_IP, IP_DROP_SOURCE_MEMBERSHIP}, {IPPROTO_IP, MCAST_JOIN_GROUP}, {IPPROTO_IP, MCAST_LEAVE_GROUP}, {IPPROTO_IP, MCAST_BLOCK_SOURCE}, {IPPROTO_IP, MCAST_UNBLOCK_SOURCE}, {IPPROTO_IP, MCAST_JOIN_SOURCE_GROUP}, {IPPROTO_IP, MCAST_LEAVE_SOURCE_GROUP}, {IPPROTO_IP, IP_DONTFRAG}, {IPPROTO_IP, IP_PKTINFO}, {IPPROTO_IP, IP_RECVTOS}, {IPPROTO_IP, IP_RECVTTL}, {IPPROTO_IPV6, IPV6_TCLASS}, {IPPROTO_IPV6, IPV6_UNICAST_HOPS}, {IPPROTO_IPV6, IPV6_MULTICAST_HOPS}, {IPPROTO_IPV6, IPV6_MULTICAST_LOOP}, {IPPROTO_IPV6, IPV6_ADD_MEMBERSHIP}, {IPPROTO_IPV6, IPV6_DROP_MEMBERSHIP}, {IPPROTO_IPV6, MCAST_JOIN_GROUP}, {IPPROTO_IPV6, MCAST_LEAVE_GROUP}, {IPPROTO_IPV6, MCAST_BLOCK_SOURCE}, {IPPROTO_IPV6, MCAST_UNBLOCK_SOURCE}, {IPPROTO_IPV6, MCAST_JOIN_SOURCE_GROUP}, {IPPROTO_IPV6, MCAST_LEAVE_SOURCE_GROUP}, {IPPROTO_IPV6, IPV6_V6ONLY}, {IPPROTO_IPV6, IPV6_DONTFRAG}, {IPPROTO_IPV6, IPV6_PKTINFO}, {IPPROTO_IPV6, IPV6_RECVTCLASS}, {IPPROTO_IPV6, IPV6_RECVHOPLIMIT}, {IPPROTO_TCP, TCP_NODELAY}, {IPPROTO_TCP, TCP_MAXSEG}, {IPPROTO_TCP, TCP_KEEPIDLE}, {IPPROTO_TCP, TCP_KEEPINTVL}, {IPPROTO_TCP, TCP_KEEPCNT}};
#define CTL(n) { static uint64_t c[(n + 7) / 8]; Frama_C_make_unknown((char *) c, sizeof(c)); /* aligned for CMSGHDR, exact when n is a multiple of 8 */ m.msg_control = c; m.msg_controllen = n; sendmsg(s, &m, f); UNK(am); m.msg_namelen = 28; m.msg_control = c; m.msg_controllen = n; recvmsg(s, &m, f); m.msg_namelen = 28; }
void eva_main(void)
{
   int_t s = Frama_C_interval(-2147483647 - 1, 2147483647), f = Frama_C_interval(-2147483647 - 1, 2147483647), i; socklen_t n, k; uint16_t u; static char_t name[80], out[64]; struct msghdr m; struct iovec v; static fd_set fs[3]; struct timeval tv; struct in_addr a1, a2; static struct in_addr sl[8]; /* 4-byte alignment of the source list is an assumption on the caller, see FINDINGS 7h */ static uint32_t ssMem[8 * sizeof(struct sockaddr_storage) / 4]; struct sockaddr_storage *ss = (struct sockaddr_storage *) ssMem; uint_t cnt; uint32_t mode; ADDRINFO h, *res; static ADDRINFO ai[3]; HOSTENT he;
   socket(Frama_C_interval(-2147483647 - 1, 2147483647), f, f);
   //@ loop unroll 20;
   for(n = -4; n <= 40; n += 4)
   {
      socklen_t room = n < 0 ? 0 : n; sockets(); UNK(am); bind(s, A(room), n); connect(s, A(room), n); sendto(s, data, Frama_C_interval(0, 64), f, A(room), n); getnameinfo(A(room < 4 ? 4 : room), n, NDET ? out : NULL, 64, NULL, 0, f); getnameinfo(A(room < 4 ? 4 : room), n, NULL, 0, out, Frama_C_interval(0, 64), f);
      getnameinfo(A(room < 4 ? 4 : room), n, out + 48, Frama_C_interval(0, 16), out, 6, f); getnameinfo(A(room < 4 ? 4 : room), n, out + 24, 40, NULL, 0, f);
      k = n; accept(s, A(room), &k); k = n; recvfrom(s, data, Frama_C_interval(0, 64), f, A(room), &k); k = n; getsockname(s, A(room), &k); k = n; getpeername(s, A(room), &k); UNK(am);
      //@ loop unroll 10;
      for(cnt = 0; cnt <= SOCKET_MAX_MULTICAST_SOURCES + 1; cnt++) { uint_t c = cnt; if(n < 16) break; UNK(ssMem); setsourcefilter(s, 0, A(room), n, Frama_C_unsigned_int_interval(0, 9), cnt, ss + 8 - cnt); getsourcefilter(s, 0, A(room), n, &mode, &c, ss + 8 - cnt); }
      UNK(v); v.iov_base = data; v.iov_len = Frama_C_interval(0, 64); m.msg_iov = &v; m.msg_iovlen = 1; m.msg_name = A(room); m.msg_namelen = n; m.msg_control = NULL; m.msg_controllen = 0; m.msg_flags = 0; sendmsg(s, &m, f); m.msg_namelen = n; recvmsg(s, &m, f);
   }
   sockets(); accept(s, NULL, NULL); recvfrom(s, data, 64, f, NULL, NULL); listen(s, f); send(s, data, Frama_C_interval(0, 64), f); recv(s, data, Frama_C_interval(0, 64), f);
   UNK(am); v.iov_base = data; v.iov_len = Frama_C_interval(0, 64); m.msg_iov = &v; m.msg_iovlen = 1; m.msg_name = A(28); m.msg_namelen = 28;
   CTL(8) CTL(16) CTL(20) CTL(24) CTL(28) CTL(32) CTL(36) CTL(40) CTL(44) CTL(48) CTL(56) CTL(64) CTL(72) CTL(80) CTL(88)
   m.msg_name = NULL; m.msg_control = NULL; recvmsg(s, &m, f); m.msg_iovlen = 2; sendmsg(s, &m, f); recvmsg(s, &m, f); sendmsg(s, NULL, f); recvmsg(s, NULL, f);
   //@ loop unroll 100;
   for(i = 0; i < sizeof(SO) / 8; i++) { sockets(); //@ loop unroll 20;
      for(n = -4; n <= 40; n += 4) { UNK(am); setsockopt(s, SO[i][0], SO[i][1], A(n < 0 ? 0 : n), n); } }
   setsockopt(s, f, f, NULL, 0); setsockopt(s, f, f, am, 40); getsockopt(s, f, f, NULL, &k); getsockopt(s, f, f, am, &(socklen_t) {40});
   //@ loop unroll 100;
   for(i = 0; i < sizeof(GO) / 8; i++) { sockets(); //@ loop unroll 20;
      for(n = -4; n <= 40; n += 4) { k = n; UNK(am); getsockopt(s, GO[i][0], GO[i][1], A(n < 0 ? 0 : n), &k); } }
   sockets(); UNK(a1); UNK(a2); UNK(sl);
   //@ loop unroll 10;
   for(cnt = 0; cnt <= SOCKET_MAX_MULTICAST_SOURCES + 1; cnt++) { uint_t c = cnt; UNK(sl); setipv4sourcefilter(s, a1, a2, Frama_C_unsigned_int_interval(0, 9), cnt, sl + 8 - cnt); getipv4sourcefilter(s, a1, a2, &mode, &c, sl + 8 - cnt); }
   setipv4sourcefilter(s, a1, a2, 0, 2, NULL); getipv4sourcefilter(s, a1, a2, NULL, NULL, NULL); cnt = 2; getipv4sourcefilter(s, a1, a2, &mode, &cnt, NULL); cnt = 2; getsourcefilter(s, 0, A(16), 16, &mode, &cnt, NULL); getsourcefilter(s, 0, A(16), 16, NULL, NULL, NULL); setsourcefilter(s, 0, A(16), 16, Frama_C_unsigned_int_interval(0, 9), 2, NULL);
   cnt = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF); ioctlsocket(s, Frama_C_unsigned_int_interval(0, 0xFFFFFFFF), &cnt); ioctlsocket(s, FIONBIO, &cnt); ioctlsocket(s, FIONREAD, &cnt); ioctlsocket(s, FIONWRITE, &cnt); ioctlsocket(s, FIONSPACE, &cnt); ioctlsocket(s, f, NULL); fcntl(s, f, f); fcntl(s, F_GETFL, 0); fcntl(s, F_SETFL, f); shutdown(s, f); closesocket(s);
   /* select: every combination of set sizes; FD_SETSIZE is the caller's limit. */
   { int c0, c1, c2;
   //@ loop unroll 10;
   for(c0 = 0; c0 <= FD_SETSIZE; c0++)
   //@ loop unroll 10;
   for(c1 = 0; c1 <= FD_SETSIZE; c1++)
   //@ loop unroll 10;
   for(c2 = 0; c2 <= FD_SETSIZE; c2++) { UNK(fs); fs[0].fd_count = c0; fs[1].fd_count = c1; fs[2].fd_count = c2; UNK(tv); select(f, &fs[0], &fs[1], &fs[2], &tv); } }
   select(f, NULL, NULL, NULL, NULL);
   //@ loop unroll 64;
   for(i = 0; i <= NET_MAX_HOSTNAME_LEN; i++) { int j; static char_t hn[NET_MAX_HOSTNAME_LEN + 1]; UNK(nif.hostname); //@ loop unroll 64;
      for(j = 0; j < i; j++) nif.hostname[j] = NDET ? Frama_C_interval(1, 127) : Frama_C_interval(-128, -1); nif.hostname[i] = 0; gethostname(hn + NET_MAX_HOSTNAME_LEN - i, i + 1); gethostname(hn, Frama_C_interval(0, i)); }
   gethostname(NULL, 5);
   UNK(name); name[79] = 0; gethostbyname(name); gethostbyname(NULL); gethostbyname_r(name, &he, NULL, 0, &i); gethostbyname_r(name, NULL, NULL, 0, &i);
   UNK(h); if(!getaddrinfo(name, name, &h, &res)) freeaddrinfo(res); if(!getaddrinfo(name, NULL, NULL, &res)) freeaddrinfo(res); if(!getaddrinfo(NULL, name, &h, &res)) freeaddrinfo(res); getaddrinfo(NULL, NULL, NULL, &res);
   ai[0].ai_next = &ai[1]; ai[1].ai_next = &ai[2]; ai[2].ai_next = NULL; freeaddrinfo(ai); getnameinfo(A(16), 16, NULL, 0, NULL, 0, f);
   //@ loop unroll 16;
   for(i = 0; i < 3; i++) { net.interfaces[i].index = i; UNK(net.interfaces[i].name); net.interfaces[i].name[sizeof(net.interfaces[i].name) - 1] = 0; }
   if_nametoindex(name); if_nametoindex(NULL); if_indextoname(Frama_C_unsigned_int_interval(0, 0xFFFFFFFF), out + 64 - sizeof(net.interfaces[0].name));
   inet_addr(name); inet_aton(name, &a1); inet_ntoa(a2); inet_ntoa_r(a2, out + 48, Frama_C_interval(1, 16)); inet_pton(AF_INET, name, am); inet_pton(AF_INET6, name, am); inet_pton(f, name, am); inet_ntop(AF_INET, am, out + 48, 16); inet_ntop(AF_INET6, am, out + 64 - INET6_ADDRSTRLEN, INET6_ADDRSTRLEN); inet_ntop(f, am, out, Frama_C_interval(0, 64));
}
