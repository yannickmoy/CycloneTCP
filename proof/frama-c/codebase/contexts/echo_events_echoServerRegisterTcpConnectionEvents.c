#include "echo/echo_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(EchoTcpConnectionState)==4 && (EchoTcpConnectionState)-1>0,"Full state enum domain");
void proofEvaGeneratedEntry(void) {
 EchoTcpConnection connection;SocketEventDesc event;Socket sockets[2];
 connection.state=ECHO_TCP_CONNECTION_STATE_CLOSED;
 echoServerRegisterTcpConnectionEvents(&connection,NULL);
 echoServerRegisterTcpConnectionEvents(&connection,&event+1);
 echoServerRegisterTcpConnectionEvents(&connection,&event);
 /*@ assert unused_event: !\initialized(&event.socket) && !\initialized(&event.eventMask); */
 /*@ assert unused_socket: !\initialized(&connection.socket); */
 /*@ assert unused_lengths: !\initialized(&connection.bufferPos) && !\initialized(&connection.bufferLen); */
 EchoTcpConnectionState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 size_t pos=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),len=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 Socket *selected=Frama_C_interval(0,1)?sockets:NULL;
 connection.state=state;connection.bufferPos=pos;connection.bufferLen=len;connection.socket=selected;
 event.socket=sockets+2;event.eventMask=123;event.eventFlags=456;
 if(state<ECHO_TCP_CONNECTION_STATE_OPEN)echoServerRegisterTcpConnectionEvents(&connection,&event);
 else if(state>ECHO_TCP_CONNECTION_STATE_OPEN)echoServerRegisterTcpConnectionEvents(&connection,&event);
 else if(pos<len)echoServerRegisterTcpConnectionEvents(&connection,&event);
 else echoServerRegisterTcpConnectionEvents(&connection,&event);
 /*@ assert socket: event.socket==(state==ECHO_TCP_CONNECTION_STATE_OPEN?selected:sockets+2); */
 /*@ assert mask: event.eventMask==(state==ECHO_TCP_CONNECTION_STATE_OPEN?(pos<len?SOCKET_EVENT_TX_READY:SOCKET_EVENT_RX_READY):123); */
 /*@ assert flags: event.eventFlags==456; */
 /*@ assert connection: connection.state==state && connection.bufferPos==pos && connection.bufferLen==len && connection.socket==selected; */
 connection.state=ECHO_TCP_CONNECTION_STATE_OPEN;connection.socket=sockets+2;connection.bufferPos=SIZE_MAX;connection.bufferLen=SIZE_MAX;
 echoServerRegisterTcpConnectionEvents(&connection,&event);
 /*@ assert maximum_equal: event.socket==sockets+2 && event.eventMask==SOCKET_EVENT_RX_READY; */
 connection.bufferPos=0;echoServerRegisterTcpConnectionEvents(&connection,&event);
 /*@ assert maximum_length: event.eventMask==SOCKET_EVENT_TX_READY; */
 connection.bufferLen=0;echoServerRegisterTcpConnectionEvents(&connection,&event);
 /*@ assert zero_equal: event.eventMask==SOCKET_EVENT_RX_READY; */
 /*@ assert buffer_unread: !\initialized(&connection.buffer[0]); */
 /*@ assert socket_unread: !\initialized(&sockets[0].timeout); */
}
