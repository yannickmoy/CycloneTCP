/* Actual no-RTOS keep-alive/clock bodies are expanded and independently checked. */
#ifndef PROOF_BSD_KEEPALIVE_HELPER_H
#define PROOF_BSD_KEEPALIVE_HELPER_H
#include "core/net.h"
#include "core/socket.h"
#if !defined(_OS_PORT_NONE_H) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Proof keep-alive helper requires the embedded no-RTOS clock backend
#endif
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && sizeof(systime_t)==4,"Reviewed keep-alive profile");
/*@
 requires \separated(socket,&systemTicks);
 requires socket==\null || \valid(socket);
 requires socket!=\null ==> \initialized(&socket->netContext);
 requires socket!=\null ==> \valid(socket->netContext);
 requires socket!=\null && enable!=0 ==> \initialized(&systemTicks);
 terminates \true; exits \false;
 behavior null_socket:
  assumes socket==\null;
  assigns \result \from indirect:socket;
  ensures \result==ERROR_INVALID_PARAMETER;
 behavior disabled:
  assumes socket!=\null && enable==0;
  assigns socket->keepAliveEnabled \from indirect:socket,indirect:enable;
  assigns \result \from indirect:socket;
  ensures \result==NO_ERROR;
  ensures socket->keepAliveEnabled==FALSE;
  ensures \initialized(&socket->keepAliveEnabled);
  ensures \initialized{Pre}(&socket->keepAliveProbeCount) ==> socket->keepAliveProbeCount==\old(socket->keepAliveProbeCount);
  ensures \initialized{Pre}(&socket->keepAliveTimestamp) ==> socket->keepAliveTimestamp==\old(socket->keepAliveTimestamp);
 behavior enabled:
  assumes socket!=\null && enable!=0;
  assigns socket->keepAliveEnabled \from indirect:socket,indirect:enable;
  assigns socket->keepAliveProbeCount \from indirect:socket,indirect:enable;
  assigns socket->keepAliveTimestamp \from systemTicks,indirect:socket,indirect:enable;
  assigns \result \from indirect:socket;
  ensures \result==NO_ERROR;
  ensures socket->keepAliveEnabled==TRUE;
  ensures socket->keepAliveProbeCount==0;
  ensures \initialized(&socket->keepAliveEnabled) && \initialized(&socket->keepAliveProbeCount) && \initialized(&socket->keepAliveTimestamp);
 complete behaviors; disjoint behaviors;
*/
error_t socketEnableKeepAlive(Socket *socket,bool_t enable);
#endif
