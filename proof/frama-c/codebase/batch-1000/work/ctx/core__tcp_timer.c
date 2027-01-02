#include "@WORK@/ctx/tcp.h"
void eva_main(void)
{
   Socket *s = &net.socketTable[0]; int k, q;
   sockets(); tcpTick(&net);
   sockets(); tcpCheckRetransmitTimer(s); sockets(); tcpCheckPersistTimer(s); sockets(); tcpCheckKeepAliveTimer(s); sockets(); tcpCheckOverrideTimer(s); sockets(); tcpCheckFinWait2Timer(s); sockets(); tcpCheckTimeWaitTimer(s);
}
