#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(NET_MAX_IF_NAME_LEN==8,"Reviewed name capacity");
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface iface,unused;iface.netContext=&context;
 uint32_t marker=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);iface.id=marker;
 char_t opaque[1];
 error_t error=netSetInterfaceName(NULL,opaque+1);
 /*@ assert null_interface: error==ERROR_INVALID_PARAMETER; */
 error=netSetInterfaceName(&unused,NULL);
 /*@ assert null_name: error==ERROR_INVALID_PARAMETER; */
 /*@ assert unused_interface: !\initialized(&unused.netContext); */
 char_t source[11];
 source[0]=(char_t)Frama_C_interval(1,255);
 source[1]=(char_t)Frama_C_interval(1,255);
 source[2]=(char_t)Frama_C_interval(1,255);
 source[3]=(char_t)Frama_C_interval(1,255);
 source[4]=(char_t)Frama_C_interval(1,255);
 source[5]=(char_t)Frama_C_interval(1,255);
 source[6]=(char_t)Frama_C_interval(1,255);
 source[7]=(char_t)Frama_C_interval(1,255);
 source[8]=(char_t)Frama_C_interval(1,255);
 source[9]=(char_t)Frama_C_interval(1,255);
 source[10]=0;
 error=netSetInterfaceName(&unused+1,source);
 /*@ assert long_unreadable_interface: error==ERROR_INVALID_LENGTH; */
 /*@ assert long_unused: !\initialized(&unused.netContext); */
 source[0]=0;
 error=netSetInterfaceName(&iface,source);
 /*@ assert success_0: error==NO_ERROR; */
 /*@ assert copied_0: \forall integer k; 0<=k<=0 ==> iface.name[k]==source[k]; */
 /*@ assert initialized_0: \initialized(iface.name+(0..0)); */
 /*@ assert terminator_0: iface.name[0]==0; */
 /*@ assert suffix_unwritten_0: !\initialized(&iface.name[1]); */
 source[1]=0;
 source[0]=(char_t)Frama_C_interval(1,255);
 error=netSetInterfaceName(&iface,source);
 /*@ assert success_1: error==NO_ERROR; */
 /*@ assert copied_1: \forall integer k; 0<=k<=1 ==> iface.name[k]==source[k]; */
 /*@ assert initialized_1: \initialized(iface.name+(0..1)); */
 /*@ assert terminator_1: iface.name[1]==0; */
 /*@ assert suffix_unwritten_1: !\initialized(&iface.name[2]); */
 source[7]=0;
 source[0]=(char_t)Frama_C_interval(1,255);
 source[1]=(char_t)Frama_C_interval(1,255);
 source[2]=(char_t)Frama_C_interval(1,255);
 source[3]=(char_t)Frama_C_interval(1,255);
 source[4]=(char_t)Frama_C_interval(1,255);
 source[5]=(char_t)Frama_C_interval(1,255);
 source[6]=(char_t)Frama_C_interval(1,255);
 error=netSetInterfaceName(&iface,source);
 /*@ assert success_7: error==NO_ERROR; */
 /*@ assert copied_7: \forall integer k; 0<=k<=7 ==> iface.name[k]==source[k]; */
 /*@ assert initialized_7: \initialized(iface.name+(0..7)); */
 /*@ assert terminator_7: iface.name[7]==0; */
 /*@ assert suffix_unwritten_7: !\initialized(&iface.name[8]); */
 source[8]=0;
 source[0]=(char_t)Frama_C_interval(1,255);
 source[1]=(char_t)Frama_C_interval(1,255);
 source[2]=(char_t)Frama_C_interval(1,255);
 source[3]=(char_t)Frama_C_interval(1,255);
 source[4]=(char_t)Frama_C_interval(1,255);
 source[5]=(char_t)Frama_C_interval(1,255);
 source[6]=(char_t)Frama_C_interval(1,255);
 source[7]=(char_t)Frama_C_interval(1,255);
 error=netSetInterfaceName(&iface,source);
 /*@ assert success_8: error==NO_ERROR; */
 /*@ assert copied_8: \forall integer k; 0<=k<=8 ==> iface.name[k]==source[k]; */
 /*@ assert initialized_8: \initialized(iface.name+(0..8)); */
 /*@ assert terminator_8: iface.name[8]==0; */
 iface.hostname[0]='X';iface.hostname[1]=0;
 error=netSetInterfaceName(&iface,iface.hostname);
 /*@ assert other_member_copy: error==NO_ERROR && iface.name[0]=='X' && iface.name[1]==0; */
 /*@ assert other_member_frame: iface.hostname[0]=='X' && iface.hostname[1]==0; */
 /*@ assert metadata_frame: iface.id==marker && iface.netContext==&context; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert context_frame: !\initialized(&context.running) && !\initialized(&context.timestamp); */
}
