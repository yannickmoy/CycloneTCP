#include "core/socket_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(SOCKET_MAX_MULTICAST_GROUPS==1 && SOCKET_MAX_MULTICAST_SOURCES==4,"Reviewed default capacities");
void proofEvaGeneratedEntry(void) {
 Socket socket;IpAddr source;SocketMulticastGroup *result;
 socket.multicastGroups[0].addr.length=(size_t)Frama_C_unsigned_long_long_interval(1,SIZE_MAX);
 result=socketCreateMulticastGroupEntry(&socket,NULL);
 /*@ assert full_null: result==\null; */
 /*@ assert full_filter_unwritten: !\initialized(&socket.multicastGroups[0].filterMode); */
 source.length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 source.ipv6Addr.b[0]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[1]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[2]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[3]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[4]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[5]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[6]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[7]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[8]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[9]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[10]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[11]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[12]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[13]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[14]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[15]=(uint8_t)Frama_C_interval(0,255);
 socket.multicastGroups[0].addr.length=0;
 result=socketCreateMulticastGroupEntry(&socket,&source);
 /*@ assert selected_first: result==&socket.multicastGroups[0]; */
 /*@ assert address_copy: result->addr==source; */
 /*@ assert address_initialized: \initialized(&result->addr); */
 /*@ assert filter_reset: result->filterMode==IP_FILTER_MODE_EXCLUDE && result->numSources==0; */
 /*@ assert source_slots_unwritten: !\initialized(&result->sources[0]); */
 /*@ assert socket_unwritten: !\initialized(&socket.type); */
 socket.multicastGroups[0].addr.length=0;
 result=socketCreateMulticastGroupEntry(&socket,&socket.multicastGroups[0].addr);
 /*@ assert same_object: result==&socket.multicastGroups[0] && result->addr.length==0; */
 /*@ assert repeat_initialized: \initialized(&result->addr); */
 /*@ assert pointer_fields_unwritten: !\initialized(&socket.netContext); */
}
