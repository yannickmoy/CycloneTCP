#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core/net.h"
#include "core/socket.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
const SocketMsg SOCKET_DEFAULT_MSG = {0}; static NetContext net; static SocketMsg got;
NetContext *netGetDefaultContext(void) { return &net; }
error_t socketSendMsg(Socket *s, const SocketMsg *m, uint_t f) { got = *m; return NO_ERROR; }
error_t getHostByName(NetInterface *i, const char_t *n, IpAddr *a, uint_t f) { a->length = 4; a->ipv4Addr = 0x0100007F; return NO_ERROR; }
void *osAllocMem(size_t n) { return malloc(n); }
void osFreeMem(void *p) { free(p); }
bool_t osCreateEvent(OsEvent *e) { return TRUE; } void osDeleteEvent(OsEvent *e) { }
static systime_t waited; bool_t osWaitForEvent(OsEvent *e, systime_t t) { waited = t; return FALSE; }
int main(int argc, char **argv)
{
   struct msghdr m; struct iovec v; memset(&m, 0, sizeof(m)); v.iov_base = "x"; v.iov_len = 1; m.msg_iov = &v; m.msg_iovlen = 1;
   switch(atoi(argv[1]))
   {
   case 1: { /* IPv6 packet information shorter than IN6_PKTINFO */
      SOCKADDR_IN6 a; memset(&a, 0, sizeof(a)); a.sin6_family = AF_INET6; m.msg_name = &a; m.msg_namelen = sizeof(a); size_t n = CMSG_LEN(sizeof(IN_PKTINFO)); CMSGHDR *c = calloc(1, n); c->cmsg_len = n; c->cmsg_level = IPPROTO_IPV6; c->cmsg_type = IPV6_PKTINFO; m.msg_control = c; m.msg_controllen = n; printf("sendmsg -> %d\n", sendmsg(0, &m, 0)); free(c); break; }
   case 2: { /* TOS then TTL, laid out with CMSG_SPACE as recvmsg and CMSG_NXTHDR do */
      SOCKADDR_IN a; memset(&a, 0, sizeof(a)); a.sin_family = AF_INET; m.msg_name = &a; m.msg_namelen = sizeof(a); size_t n = 2 * CMSG_SPACE(sizeof(int_t)); uint8_t *b = calloc(1, n); CMSGHDR *c = (CMSGHDR *) b; c->cmsg_len = CMSG_LEN(sizeof(int_t)); c->cmsg_level = IPPROTO_IP; c->cmsg_type = IP_TOS; *(int_t *) CMSG_DATA(c) = 11;
      c = (CMSGHDR *) (b + CMSG_SPACE(sizeof(int_t))); c->cmsg_len = CMSG_LEN(sizeof(int_t)); c->cmsg_level = IPPROTO_IP; c->cmsg_type = IP_TTL; *(int_t *) CMSG_DATA(c) = 22; m.msg_control = b; m.msg_controllen = n; int_t r = sendmsg(0, &m, 0); printf("sendmsg -> %d, tos %d (11 expected), ttl %d (22 expected)\n", r, got.tos, got.ttl); free(b); break; }
   case 3: { struct addrinfo *r = NULL; int_t e = getaddrinfo("localhost", NULL, NULL, &r); printf("getaddrinfo -> %d, port %d\n", e, e ? -1 : ntohs(((SOCKADDR_IN *) r->ai_addr)->sin_port)); if(!e) freeaddrinfo(r); break; }
   case 4: { struct timeval t = {3000000, 0}; printf("select -> %d", select(0, NULL, NULL, NULL, &t)); printf(", waited %lu ms (3000000000 expected)\n", (unsigned long) waited); break; }
   case 5: { SOCKADDR_IN a; char s[8]; memset(&a, 0, sizeof(a)); a.sin_family = AF_INET; a.sin_port = htons(80); getnameinfo((SOCKADDR *) &a, sizeof(a), NULL, 0, s, sizeof(s), 0); printf("getnameinfo port %s (80 expected)\n", s); break; }
   }
   return 0;
}
