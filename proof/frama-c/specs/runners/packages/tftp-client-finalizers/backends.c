#include <stdlib.h>
#include "core/net.h"
#include "core/ip.h"
#include "core/tcp_misc.h"
/* Actual constant declaration and initializer from core/ip.c; no successful backend. */
const IpAddr IP_ADDR_UNSPECIFIED = {0};
void ipUpdateMulticastFilter(NetContext *context,NetInterface *interface,const IpAddr *groupAddr) { (void)context;(void)interface;(void)groupAddr;abort(); }
error_t tcpAbort(Socket *socket) { (void)socket;abort(); }
void netBufferFree(NetBuffer *buffer) { (void)buffer;abort(); }
