#include "proof/frama-c/models/snmp_boot_clock.h"
#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires pinned no-RTOS clock
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(systime_t)==4,"Reviewed integer layout");
void proofEvaGeneratedEntry(void) {
 NatContext context;NatSession sessions[4];
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 natTick(NULL);
 context.numSessions=0;natTick(&context);
 /*@ assert empty_pointer_unread: !\initialized(&context.sessions); */
 /*@ assert count_preserved: context.numSessions==0; */
 context.sessions=sessions;context.numSessions=Frama_C_interval(0,4);uint_t count=context.numSessions;
 sessions[0].protocol=0;sessions[1].protocol=0;sessions[2].protocol=0;sessions[3].protocol=0;
 natTick(&context);
 /*@ assert zero_untouched: sessions[0].protocol==0 && sessions[1].protocol==0 && sessions[2].protocol==0 && sessions[3].protocol==0; */
 /*@ assert zero_time_unread: !\initialized(&sessions[0].timestamp); */
 Ipv4Protocol marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t stamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 sessions[0].protocol=IPV4_PROTOCOL_TCP;sessions[1].protocol=IPV4_PROTOCOL_UDP;sessions[2].protocol=IPV4_PROTOCOL_ICMP;sessions[3].protocol=marker;
 sessions[0].timestamp=stamp;sessions[1].timestamp=stamp;sessions[2].timestamp=stamp;sessions[3].timestamp=stamp;
 natTick(&context);
 /*@ assert tcp_result: sessions[0].protocol==IPV4_PROTOCOL_TCP || sessions[0].protocol==0; */
 /*@ assert udp_result: sessions[1].protocol==IPV4_PROTOCOL_UDP || sessions[1].protocol==0; */
 /*@ assert icmp_result: sessions[2].protocol==IPV4_PROTOCOL_ICMP || sessions[2].protocol==0; */
 /*@ assert other_result: sessions[3].protocol==marker || sessions[3].protocol==0; */
 /*@ assert timestamp_frame: sessions[0].timestamp==stamp && sessions[1].timestamp==stamp && sessions[2].timestamp==stamp && sessions[3].timestamp==stamp; */
 /*@ assert table_initialized: \forall integer j; 0<=j<4 ==> \initialized(&sessions[j].protocol); */
 /*@ assert metadata_frame: context.numSessions==count && context.sessions==sessions; */
 /*@ assert unused_unread: !\initialized(&context.netContext) && !\initialized(&context.running) && !\initialized(&sessions[0].privateInterface); */
 natTick(&context);
 /*@ assert repeat_tcp: sessions[0].protocol==IPV4_PROTOCOL_TCP || sessions[0].protocol==0; */
 /*@ assert repeat_other: sessions[3].protocol==marker || sessions[3].protocol==0; */
}
