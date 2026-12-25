#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_WINDOW_SCALE_SUPPORT==ENABLED && SOCKET_MAX_COUNT>0 && sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(TcpState)==4 && (TcpState)-1>0 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed receive-buffer widths");
void proofEvaGeneratedEntry(void){
 NetContext context;Socket *socket=&context.socketTable[0];socket->netContext=&context;socket->state=TCP_STATE_CLOSED;socket->type=SOCKET_TYPE_STREAM;socket->rxBufferSize=0;int_t value=-1;
 int_t result=socketSetSoRcvBufOption(socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket->errnoCode==EFAULT; */
 /*@ assert short_field_unwritten: !\initialized(&socket->rcvWndShift) && socket->rxBufferSize==0; */
 result=socketSetSoRcvBufOption(socket,&value,4);
 /*@ assert ignored_rejection_status: result==SOCKET_SUCCESS; */
 /*@ assert rejected_field_unwritten: !\initialized(&socket->rcvWndShift) && socket->rxBufferSize==0; */
 /*@ assert rejected_errno_unchanged: socket->errnoCode==EFAULT; */
 size_t oldSize=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 uint8_t oldShift=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 uint_t type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 TcpState state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t input=Frama_C_interval(INT_MIN,INT_MAX),savedErrno=Frama_C_interval(INT_MIN,INT_MAX);
 socklen_t length=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldSize) && \initialized(&oldShift) && \initialized(&type) && \initialized(&state) && \initialized(&input) && \initialized(&savedErrno) && \initialized(&length); */
 socket->rxBufferSize=oldSize;socket->rcvWndShift=oldShift;socket->type=type;socket->state=state;socket->errnoCode=savedErrno;value=input;
 if(length<4)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(socket->type<SOCKET_TYPE_STREAM)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(socket->type>SOCKET_TYPE_STREAM)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(socket->state!=TCP_STATE_CLOSED)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(value<0)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(value==0)result=socketSetSoRcvBufOption(socket,&value,length);
 else if(value>TCP_MAX_RX_BUFFER_SIZE)result=socketSetSoRcvBufOption(socket,&value,length);
 else result=socketSetSoRcvBufOption(socket,&value,length);
 /*@ assert exact_status: result==(length<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_buffer: socket->rxBufferSize==(length>=4 && type==SOCKET_TYPE_STREAM && state==TCP_STATE_CLOSED && 1<=input<=TCP_MAX_RX_BUFFER_SIZE ? (size_t)input : oldSize); */
 /*@ assert exact_shift: socket->rcvWndShift==(length>=4 && type==SOCKET_TYPE_STREAM && state==TCP_STATE_CLOSED && 1<=input<=TCP_MAX_RX_BUFFER_SIZE ? 0 : oldShift); */
 /*@ assert shift_initialized: \initialized(&socket->rcvWndShift); */
 /*@ assert buffer_initialized: \initialized(&socket->rxBufferSize); */
 /*@ assert exact_errno: socket->errnoCode==(length<4 ? EFAULT : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert context_unchanged: socket->netContext==&context; */
 /*@ assert type_unchanged: socket->type==type; */
 /*@ assert state_unchanged: socket->state==state; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert unrelated_unwritten: !\initialized(&socket->interface); */
 size_t ignoredSize=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 /*@ assert null_argument_initialized: \initialized(&ignoredSize); */
 error_t nullResult=socketSetRxBufferSize(NULL,ignoredSize);
 /*@ assert null_helper_status: nullResult==ERROR_INVALID_PARAMETER; */
}
