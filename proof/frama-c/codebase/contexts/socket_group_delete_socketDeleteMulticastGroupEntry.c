#include "core/socket_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint_t before;SocketMulticastGroup group;uint_t after;} entry;
 socketDeleteMulticastGroupEntry(&entry.group);
 /*@ assert length_zero: entry.group.addr.length==0; */
 /*@ assert exact_copy: entry.group.addr==IP_ADDR_UNSPECIFIED; */
 /*@ assert output_initialized: \initialized(&entry.group.addr); */
 /*@ assert guards_unwritten: !\initialized(&entry.before) && !\initialized(&entry.after); */
 uint_t marker=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 entry.before=marker;entry.after=marker;entry.group.addr.length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 entry.group.addr.ipv6Addr.dw[0]=marker;entry.group.addr.ipv6Addr.dw[1]=marker;entry.group.addr.ipv6Addr.dw[2]=marker;entry.group.addr.ipv6Addr.dw[3]=marker;
#if SOCKET_MAX_MULTICAST_SOURCES > 0
 entry.group.numSources=marker;
#endif
 socketDeleteMulticastGroupEntry(&entry.group);
 /*@ assert repeat_length: entry.group.addr.length==0; */
 /*@ assert repeat_copy: entry.group.addr==IP_ADDR_UNSPECIFIED; */
 /*@ assert guards_preserved: entry.before==marker && entry.after==marker; */
 /*@ assert repeat_initialized: \initialized(&entry.group.addr); */
#if SOCKET_MAX_MULTICAST_SOURCES > 0
 /*@ assert count_preserved: entry.group.numSources==marker; */
 /*@ assert mode_unwritten: !\initialized(&entry.group.filterMode); */
#endif
}
