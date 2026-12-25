/* Contracts checked against actual core/socket.c and no-RTOS lock bodies. */
#ifndef PROOF_BSD_SCALAR_SOCKET_HELPERS_H
#define PROOF_BSD_SCALAR_SOCKET_HELPERS_H
#include "core/net.h"
#include "core/socket.h"
#ifndef _OS_PORT_NONE_H
#error Proof scalar socket helpers require the actual no-RTOS backend
#endif
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8,"Reviewed scalar socket widths");
_Static_assert(TCP_SUPPORT==ENABLED && 0<TCP_MIN_MSS && TCP_MIN_MSS<=TCP_MAX_MSS && TCP_MAX_MSS<=UINT16_MAX,"Reviewed MSS clamp bounds");
/*@
   requires socket==\null || \valid(socket);
   requires socket!=\null ==> \initialized(&socket->netContext) && \initialized(&socket->options);
   requires socket!=\null ==> \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior null_socket:
      assumes socket==\null;
      assigns \result \from indirect:socket;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior live_socket:
      assumes socket!=\null;
      assigns socket->options \from socket->options,indirect:socket,indirect:enable;
      assigns \result \from indirect:socket;
      ensures \result==NO_ERROR;
      ensures socket->options==(enable!=0 ? (\old(socket->options) | SOCKET_OPTION_BROADCAST) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_BROADCAST));
      ensures \initialized(&socket->options);
   complete behaviors;
   disjoint behaviors;
*/
error_t socketEnableBroadcast(Socket *socket,bool_t enable);
/*@
   requires socket==\null || \valid(socket);
   requires socket!=\null ==> \initialized(&socket->netContext);
   requires socket!=\null ==> \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior null_socket:
      assumes socket==\null;
      assigns \result \from indirect:socket;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior live_socket:
      assumes socket!=\null;
      assigns socket->mss \from mss,indirect:mss,indirect:socket;
      assigns \result \from indirect:socket;
      ensures \result==NO_ERROR;
      ensures socket->mss==(uint16_t)(\old(mss)<TCP_MIN_MSS ? TCP_MIN_MSS : (\old(mss)>TCP_MAX_MSS ? TCP_MAX_MSS : \old(mss)));
      ensures \initialized(&socket->mss);
   complete behaviors;
   disjoint behaviors;
*/
error_t socketSetMaxSegmentSize(Socket *socket,size_t mss);
#endif
