#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(NET_MAX_HOSTNAME_LEN==24,"Reviewed name capacity");
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface iface,unused;iface.netContext=&context;
 uint32_t marker=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);iface.id=marker;
 char_t opaque[1];
 error_t error=netSetHostname(NULL,opaque+1);
 /*@ assert null_interface: error==ERROR_INVALID_PARAMETER; */
 error=netSetHostname(&unused,NULL);
 /*@ assert null_name: error==ERROR_INVALID_PARAMETER; */
 /*@ assert unused_interface: !\initialized(&unused.netContext); */
 char_t source[27];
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
 source[10]=(char_t)Frama_C_interval(1,255);
 source[11]=(char_t)Frama_C_interval(1,255);
 source[12]=(char_t)Frama_C_interval(1,255);
 source[13]=(char_t)Frama_C_interval(1,255);
 source[14]=(char_t)Frama_C_interval(1,255);
 source[15]=(char_t)Frama_C_interval(1,255);
 source[16]=(char_t)Frama_C_interval(1,255);
 source[17]=(char_t)Frama_C_interval(1,255);
 source[18]=(char_t)Frama_C_interval(1,255);
 source[19]=(char_t)Frama_C_interval(1,255);
 source[20]=(char_t)Frama_C_interval(1,255);
 source[21]=(char_t)Frama_C_interval(1,255);
 source[22]=(char_t)Frama_C_interval(1,255);
 source[23]=(char_t)Frama_C_interval(1,255);
 source[24]=(char_t)Frama_C_interval(1,255);
 source[25]=(char_t)Frama_C_interval(1,255);
 source[26]=0;
 error=netSetHostname(&unused+1,source);
 /*@ assert long_unreadable_interface: error==ERROR_INVALID_LENGTH; */
 /*@ assert long_unused: !\initialized(&unused.netContext); */
 source[0]=0;
 error=netSetHostname(&iface,source);
 /*@ assert success_0: error==NO_ERROR; */
 /*@ assert copied_0: \forall integer k; 0<=k<=0 ==> iface.hostname[k]==source[k]; */
 /*@ assert initialized_0: \initialized(iface.hostname+(0..0)); */
 /*@ assert terminator_0: iface.hostname[0]==0; */
 /*@ assert suffix_unwritten_0: !\initialized(&iface.hostname[1]); */
 source[1]=0;
 source[0]=(char_t)Frama_C_interval(1,255);
 error=netSetHostname(&iface,source);
 /*@ assert success_1: error==NO_ERROR; */
 /*@ assert copied_1: \forall integer k; 0<=k<=1 ==> iface.hostname[k]==source[k]; */
 /*@ assert initialized_1: \initialized(iface.hostname+(0..1)); */
 /*@ assert terminator_1: iface.hostname[1]==0; */
 /*@ assert suffix_unwritten_1: !\initialized(&iface.hostname[2]); */
 source[23]=0;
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
 source[10]=(char_t)Frama_C_interval(1,255);
 source[11]=(char_t)Frama_C_interval(1,255);
 source[12]=(char_t)Frama_C_interval(1,255);
 source[13]=(char_t)Frama_C_interval(1,255);
 source[14]=(char_t)Frama_C_interval(1,255);
 source[15]=(char_t)Frama_C_interval(1,255);
 source[16]=(char_t)Frama_C_interval(1,255);
 source[17]=(char_t)Frama_C_interval(1,255);
 source[18]=(char_t)Frama_C_interval(1,255);
 source[19]=(char_t)Frama_C_interval(1,255);
 source[20]=(char_t)Frama_C_interval(1,255);
 source[21]=(char_t)Frama_C_interval(1,255);
 source[22]=(char_t)Frama_C_interval(1,255);
 error=netSetHostname(&iface,source);
 /*@ assert success_23: error==NO_ERROR; */
 /*@ assert copied_23: \forall integer k; 0<=k<=23 ==> iface.hostname[k]==source[k]; */
 /*@ assert initialized_23: \initialized(iface.hostname+(0..23)); */
 /*@ assert terminator_23: iface.hostname[23]==0; */
 /*@ assert suffix_unwritten_23: !\initialized(&iface.hostname[24]); */
 source[24]=0;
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
 source[10]=(char_t)Frama_C_interval(1,255);
 source[11]=(char_t)Frama_C_interval(1,255);
 source[12]=(char_t)Frama_C_interval(1,255);
 source[13]=(char_t)Frama_C_interval(1,255);
 source[14]=(char_t)Frama_C_interval(1,255);
 source[15]=(char_t)Frama_C_interval(1,255);
 source[16]=(char_t)Frama_C_interval(1,255);
 source[17]=(char_t)Frama_C_interval(1,255);
 source[18]=(char_t)Frama_C_interval(1,255);
 source[19]=(char_t)Frama_C_interval(1,255);
 source[20]=(char_t)Frama_C_interval(1,255);
 source[21]=(char_t)Frama_C_interval(1,255);
 source[22]=(char_t)Frama_C_interval(1,255);
 source[23]=(char_t)Frama_C_interval(1,255);
 error=netSetHostname(&iface,source);
 /*@ assert success_24: error==NO_ERROR; */
 /*@ assert copied_24: \forall integer k; 0<=k<=24 ==> iface.hostname[k]==source[k]; */
 /*@ assert initialized_24: \initialized(iface.hostname+(0..24)); */
 /*@ assert terminator_24: iface.hostname[24]==0; */
 iface.name[0]='X';iface.name[1]=0;
 error=netSetHostname(&iface,iface.name);
 /*@ assert other_member_copy: error==NO_ERROR && iface.hostname[0]=='X' && iface.hostname[1]==0; */
 /*@ assert other_member_frame: iface.name[0]=='X' && iface.name[1]==0; */
 /*@ assert metadata_frame: iface.id==marker && iface.netContext==&context; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert context_frame: !\initialized(&context.running) && !\initialized(&context.timestamp); */
}
