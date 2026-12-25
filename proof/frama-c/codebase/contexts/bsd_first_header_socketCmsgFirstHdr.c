#include "core/bsd_socket_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(CMSGHDR)==16,"Reviewed active BSD profile and widths");
void proofEvaGeneratedEntry(void) {
 MSGHDR msg;CMSGHDR header;CMSGHDR *result;
 result=socketCmsgFirstHdr(NULL);
 /*@ assert null_message: result==\null; */
 msg.msg_controllen=Frama_C_unsigned_long_long_interval(0,sizeof(CMSGHDR)-1);
 result=socketCmsgFirstHdr(&msg);
 /*@ assert short_message: result==\null; */
 /*@ assert unused_pointer: !\initialized(&msg.msg_control); */
 /*@ assert unused_flags: !\initialized(&msg.msg_flags); */
 msg.msg_controllen=Frama_C_unsigned_long_long_interval(sizeof(CMSGHDR),SIZE_MAX);
 msg.msg_control=NULL;
 result=socketCmsgFirstHdr(&msg);
 /*@ assert null_control: result==\null; */
 msg.msg_control=&header;
 result=socketCmsgFirstHdr(&msg);
 /*@ assert exact_pointer: result==&header; */
 /*@ assert untouched_header: !\initialized(&header.cmsg_len); */
 /*@ assert pointer_preserved: msg.msg_control==&header; */
 /*@ assert length_preserved: msg.msg_controllen>=sizeof(CMSGHDR); */
 static const CMSGHDR readonly_header={SIZE_MAX,-1,2147483647};
 static const MSGHDR readonly_message={.msg_control=(void *)&readonly_header,.msg_controllen=SIZE_MAX};
 result=socketCmsgFirstHdr((MSGHDR *)&readonly_message);
 /*@ assert readonly_pointer: result==&readonly_header; */
 /*@ assert readonly_length: readonly_message.msg_controllen==SIZE_MAX; */
 /*@ assert readonly_contents: readonly_header.cmsg_len==SIZE_MAX && readonly_header.cmsg_level==-1 && readonly_header.cmsg_type==2147483647; */
}
