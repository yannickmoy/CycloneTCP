#include "core/socket.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
   Socket socket;
   IpAddr input;
   const IpAddr *source;
   uint16_t port = Frama_C_interval(0, 65535);
   osMemset(&socket, 0, sizeof(socket));
   Frama_C_make_unknown(&input, sizeof(input));
   Frama_C_make_unknown(&socket.localIpAddr, sizeof(socket.localIpAddr));
   socket.type = Frama_C_interval(0, 6);
   source = Frama_C_interval(0, 1) ? &input : &socket.localIpAddr;
   socketBind(NULL, source, port);
   socketBind(&socket, NULL, port);
   socketBind(&socket, source, port);
}
