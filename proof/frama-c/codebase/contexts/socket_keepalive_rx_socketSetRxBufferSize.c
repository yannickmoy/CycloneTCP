#include "core/socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_WINDOW_SCALE_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(TcpState)==4 && (TcpState)-1>0 && sizeof(uint_t)==4 && TCP_MAX_RX_BUFFER_SIZE<=UINT16_MAX,"Reviewed receive-buffer profile");
void proofEvaGeneratedEntry(void){
 NetContext context;Socket *socket=&context.socketTable[0];socket->netContext=&context;socket->type=SOCKET_TYPE_DGRAM;socket->state=TCP_STATE_CLOSED;
 size_t size=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 /*@ assert size_initialized: \initialized(&size); */
 error_t result=socketSetRxBufferSize(NULL,size);
 /*@ assert null_status: result==ERROR_INVALID_PARAMETER; */
 result=socketSetRxBufferSize(socket,size);
 /*@ assert wrong_type_status: result==ERROR_INVALID_SOCKET; */
 /*@ assert wrong_type_unwritten: !\initialized(&socket->rxBufferSize) && !\initialized(&socket->rcvWndShift); */
 socket->type=SOCKET_TYPE_STREAM;result=socketSetRxBufferSize(socket,0);
 /*@ assert zero_size_status: result==ERROR_INVALID_PARAMETER; */
 /*@ assert zero_size_unwritten: !\initialized(&socket->rxBufferSize) && !\initialized(&socket->rcvWndShift); */
 size_t oldSize=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 uint8_t oldShift=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 uint_t type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 TcpState state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldSize) && \initialized(&oldShift) && \initialized(&type) && \initialized(&state); */
 socket->rxBufferSize=oldSize;socket->rcvWndShift=oldShift;socket->type=type;socket->state=state;
 if(socket->type<SOCKET_TYPE_STREAM)result=socketSetRxBufferSize(socket,size);
 else if(socket->type>SOCKET_TYPE_STREAM)result=socketSetRxBufferSize(socket,size);
 else if(socket->state!=TCP_STATE_CLOSED)result=socketSetRxBufferSize(socket,size);
 else if(size<1)result=socketSetRxBufferSize(socket,size);
 else if(size>TCP_MAX_RX_BUFFER_SIZE)result=socketSetRxBufferSize(socket,size);
 else result=socketSetRxBufferSize(socket,size);
 /*@ assert exact_status: result==(type!=SOCKET_TYPE_STREAM || state!=TCP_STATE_CLOSED ? ERROR_INVALID_SOCKET : (size<1 || size>TCP_MAX_RX_BUFFER_SIZE ? ERROR_INVALID_PARAMETER : NO_ERROR)); */
 /*@ assert exact_buffer: socket->rxBufferSize==(result==NO_ERROR ? size : oldSize); */
 /*@ assert exact_shift: socket->rcvWndShift==(result==NO_ERROR ? 0 : oldShift); */
 /*@ assert fields_initialized: \initialized(&socket->rxBufferSize) && \initialized(&socket->rcvWndShift); */
 /*@ assert type_frame: socket->type==type; */
 /*@ assert state_frame: socket->state==state; */
 /*@ assert context_frame: socket->netContext==&context; */
 /*@ assert unrelated_unwritten: !\initialized(&socket->interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
}
