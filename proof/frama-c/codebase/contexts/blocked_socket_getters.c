/* Concrete disjoint storage for the successful getter paths. Independent WP
 * covers the complete contracts; this context excludes nullable arguments.
 */
#include "core/socket.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   Socket socket;
   IpAddr address;
   uint16_t port;
   osMemset(&socket, 0, sizeof(socket));
   Frama_C_make_unknown(&socket.localIpAddr, sizeof(socket.localIpAddr));
   socket.localPort = Frama_C_interval(0, 65535);
   socketGetLocalAddr(&socket, &address, &port);
   Frama_C_make_unknown(&socket.remoteIpAddr, sizeof(socket.remoteIpAddr));
   socket.remotePort = Frama_C_interval(0, 65535);
   socketGetRemoteAddr(&socket, &address, &port);
}
