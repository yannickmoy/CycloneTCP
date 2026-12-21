/* Declaration-only probes to trigger specification generation, not proof harnesses. */
#include "core/socket_misc.h"

Socket *genAllocate(NetContext *c, uint_t t, uint_t p) { return socketAllocate(c, t, p); }
void genRegister(Socket *s, OsEvent *e, uint_t m) { socketRegisterEvents(s, e, m); }
void genUnregister(Socket *s) { socketUnregisterEvents(s); }
uint_t genEvents(Socket *s) { return socketGetEvents(s); }
bool_t genFilter(Socket *s, const IpAddr *d, const IpAddr *a) { return socketMulticastFilter(s, d, a); }
SocketMulticastGroup *genCreate(Socket *s, const IpAddr *a) { return socketCreateMulticastGroupEntry(s, a); }
SocketMulticastGroup *genFindGroup(Socket *s, const IpAddr *a) { return socketFindMulticastGroupEntry(s, a); }
void genDelete(SocketMulticastGroup *g) { socketDeleteMulticastGroupEntry(g); }
error_t genAdd(SocketMulticastGroup *g, const IpAddr *a) { return socketAddMulticastSrcAddr(g, a); }
void genRemove(SocketMulticastGroup *g, const IpAddr *a) { socketRemoveMulticastSrcAddr(g, a); }
int_t genFindSource(SocketMulticastGroup *g, const IpAddr *a) { return socketFindMulticastSrcAddr(g, a); }
