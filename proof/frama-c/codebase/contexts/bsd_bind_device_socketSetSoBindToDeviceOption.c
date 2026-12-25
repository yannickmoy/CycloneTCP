#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0 && sizeof(uint_t)==4 && NET_MAX_IF_NAME_LEN>=3,"Reviewed device-binding profile");
void proofEvaGeneratedEntry(void){
 NetContext context;Socket *socket=&context.socketTable[0];socket->netContext=&context;
 int_t result=socketSetSoBindToDeviceOption(socket,NULL,-1);
 /*@ assert negative_unbind: result==SOCKET_SUCCESS && socket->interface==\null; */
 /*@ assert negative_no_errno: !\initialized(&socket->errnoCode); */
 context.numInterfaces=0;
 result=socketSetSoBindToDeviceOption(socket,NULL,INT_MAX);
 /*@ assert empty_table: result==SOCKET_ERROR && socket->errnoCode==EINVAL && socket->interface==\null; */
 NetInterface interfaces[3];context.interfaces=interfaces;context.numInterfaces=3;
 char unused;result=socketSetSoBindToDeviceOption(socket,&unused,0);
 /*@ assert zero_binds_first: result==SOCKET_SUCCESS && socket->interface==interfaces; */
 /*@ assert zero_names_unwritten: !\initialized(&interfaces[0].name[0]); */
 interfaces[0].name[0]='a';interfaces[0].name[1]=0;
 interfaces[1].name[0]='b';interfaces[1].name[1]=0;
 interfaces[2].name[0]='b';interfaces[2].name[1]=0;
 char name[2]={'b',0};
 result=socketSetSoBindToDeviceOption(socket,name,1);
 /*@ assert prefix_first_match: result==SOCKET_SUCCESS && socket->interface==interfaces+1; */
 result=socketSetSoBindToDeviceOption(socket,name,INT_MAX);
 /*@ assert full_first_match: result==SOCKET_SUCCESS && socket->interface==interfaces+1; */
 name[0]='c';result=socketSetSoBindToDeviceOption(socket,name,1);
 /*@ assert absent_name: result==SOCKET_ERROR && socket->errnoCode==EINVAL && socket->interface==interfaces+1; */
 char byte=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);uint_t count=(uint_t)Frama_C_interval(0,3);int_t savedErrno=Frama_C_interval(INT_MIN,INT_MAX);socklen_t length=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&byte) && \initialized(&count) && \initialized(&savedErrno) && \initialized(&length); */
 name[0]=byte;context.numInterfaces=count;socket->errnoCode=savedErrno;socket->interface=interfaces+2;
 if(length<0)result=socketSetSoBindToDeviceOption(socket,name,length);
 else if(context.numInterfaces==0)result=socketSetSoBindToDeviceOption(socket,name,length);
 else if(length==0)result=socketSetSoBindToDeviceOption(socket,name,length);
 else if(length==1)result=socketSetSoBindToDeviceOption(socket,name,length);
 else result=socketSetSoBindToDeviceOption(socket,name,length);
 /*@ assert status_range: result==SOCKET_SUCCESS || result==SOCKET_ERROR; */
 /*@ assert negative_case: length<0 ==> result==SOCKET_SUCCESS && socket->interface==\null; */
 /*@ assert zero_case: length==0 && count>0 ==> result==SOCKET_SUCCESS && socket->interface==interfaces; */
 /*@ assert error_code: result==SOCKET_ERROR ==> socket->errnoCode==EINVAL && socket->interface==interfaces+2; */
 /*@ assert success_errno: result==SOCKET_SUCCESS ==> socket->errnoCode==savedErrno; */
 /*@ assert input_frame: name[0]==byte && name[1]==0; */
 /*@ assert context_frame: socket->netContext==&context && context.numInterfaces==count && context.interfaces==interfaces; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert unrelated_unwritten: !\initialized(&socket->type); */
}
