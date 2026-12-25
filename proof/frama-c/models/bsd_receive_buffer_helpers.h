/* Contracts checked against actual socket and TCP bodies with no-RTOS locks. */
#ifndef PROOF_BSD_RECEIVE_BUFFER_HELPERS_H
#define PROOF_BSD_RECEIVE_BUFFER_HELPERS_H
#include "core/net.h"
#include "core/socket.h"
#ifndef _OS_PORT_NONE_H
#error Proof receive-buffer helpers require the actual no-RTOS backend
#endif
_Static_assert(TCP_SUPPORT==ENABLED && TCP_WINDOW_SCALE_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(TcpState)==4 && (TcpState)-1>0 && sizeof(uint_t)==4 && TCP_MAX_RX_BUFFER_SIZE>0 && TCP_MAX_RX_BUFFER_SIZE<=UINT16_MAX,"Reviewed receive-buffer profile");
/*@
 requires \valid_read(socket) && \initialized(&socket->netContext) && \initialized(&socket->state);
 requires \valid(socket->netContext);
 terminates \true; exits \false;
 assigns \result \from socket->state,indirect:socket;
 ensures \result==socket->state;
*/
TcpState tcpGetState(Socket *socket);
/*@
 requires socket==\null || \valid(socket);
 requires socket!=\null ==> \initialized(&socket->netContext) && \initialized(&socket->state) && \initialized(&socket->type);
 requires socket!=\null ==> \valid(socket->netContext);
 terminates \true; exits \false;
 behavior null_socket:
  assumes socket==\null;
  assigns \result \from indirect:socket;
  ensures \result==ERROR_INVALID_PARAMETER;
 behavior rejected:
  assumes socket!=\null;
  assumes socket->type!=SOCKET_TYPE_STREAM || socket->state!=TCP_STATE_CLOSED || size<1 || size>TCP_MAX_RX_BUFFER_SIZE;
  assigns \result \from indirect:socket,indirect:socket->type,indirect:socket->state,indirect:size;
  ensures \result==(socket->type!=SOCKET_TYPE_STREAM || socket->state!=TCP_STATE_CLOSED ? ERROR_INVALID_SOCKET : ERROR_INVALID_PARAMETER);
  ensures \initialized{Pre}(&socket->rxBufferSize) ==> socket->rxBufferSize==\old(socket->rxBufferSize);
  ensures \initialized{Pre}(&socket->rcvWndShift) ==> socket->rcvWndShift==\old(socket->rcvWndShift);
 behavior accepted:
  assumes socket!=\null;
  assumes socket->type==SOCKET_TYPE_STREAM && socket->state==TCP_STATE_CLOSED && 1<=size<=TCP_MAX_RX_BUFFER_SIZE;
  assigns socket->rxBufferSize \from size,indirect:size,indirect:socket,indirect:socket->type,indirect:socket->state;
  assigns socket->rcvWndShift \from size,indirect:size,indirect:socket,indirect:socket->type,indirect:socket->state;
  assigns \result \from indirect:socket,indirect:socket->type,indirect:socket->state,indirect:size;
  ensures \result==NO_ERROR;
  ensures socket->rxBufferSize==size;
  ensures \initialized(&socket->rxBufferSize);
  ensures socket->rcvWndShift==0;
  ensures \initialized(&socket->rcvWndShift);
 complete behaviors; disjoint behaviors;
*/
error_t socketSetRxBufferSize(Socket *socket,size_t size);
#endif
