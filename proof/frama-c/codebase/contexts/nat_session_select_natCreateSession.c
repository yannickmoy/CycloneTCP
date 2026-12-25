#include "proof/frama-c/models/snmp_boot_clock.h"
#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires pinned no-RTOS clock
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(systime_t)==4,"Reviewed integer layout");
void proofEvaGeneratedEntry(void) {
 NatContext context;NatSession sessions[4];NatSession *result;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.numSessions=0;result=natCreateSession(&context);
 /*@ assert empty_null: result==\null; */
 /*@ assert empty_unread: !\initialized(&context.sessions); */
 context.sessions=sessions;context.numSessions=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 sessions[0].protocol=IPV4_PROTOCOL_NONE;result=natCreateSession(&context);
 /*@ assert first_free: result==&sessions[0]; */
 /*@ assert suffix_unread: !\initialized(&sessions[1].protocol); */
 /*@ assert stamp_unread: !\initialized(&sessions[0].timestamp); */
 sessions[0].protocol=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);sessions[1].protocol=IPV4_PROTOCOL_NONE;context.numSessions=Frama_C_unsigned_long_long_interval(2,UINT32_MAX);
 result=natCreateSession(&context);
 /*@ assert second_free: result==&sessions[1]; */
 /*@ assert later_unread: !\initialized(&sessions[2].protocol); */
 context.numSessions=1;result=natCreateSession(&context);
 /*@ assert sole_busy: result==&sessions[0]; */
 /*@ assert sole_stamp_unread: !\initialized(&sessions[0].timestamp); */
 sessions[1].protocol=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);sessions[2].protocol=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);sessions[3].protocol=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 sessions[0].timestamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);sessions[1].timestamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);sessions[2].timestamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);sessions[3].timestamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 {
 context.numSessions=2;uint_t count=context.numSessions;Ipv4Protocol first=sessions[0].protocol;systime_t stamp=sessions[0].timestamp;
 result=natCreateSession(&context);
 /*@ assert occupied_member_2: \exists integer j; 0<=j<count && result==&sessions[j]; */
 /*@ assert occupied_valid_2: \valid_read(result); */
 /*@ assert occupied_initialized_2: \initialized(&result->protocol); */
 /*@ assert scalar_frames_2: context.numSessions==count && sessions[0].protocol==first && sessions[0].timestamp==stamp; */
 /*@ assert pointer_frame_2: context.sessions==sessions; */
 /*@ assert unused_unread_2: !\initialized(&context.running) && !\initialized(&context.netContext) && !\initialized(&sessions[0].privateInterface); */
 result=natCreateSession(&context);
 /*@ assert repeat_member_2: \exists integer j; 0<=j<count && result==&sessions[j]; */
 }
 {
 context.numSessions=3;uint_t count=context.numSessions;Ipv4Protocol first=sessions[0].protocol;systime_t stamp=sessions[0].timestamp;
 result=natCreateSession(&context);
 /*@ assert occupied_member_3: \exists integer j; 0<=j<count && result==&sessions[j]; */
 /*@ assert occupied_valid_3: \valid_read(result); */
 /*@ assert occupied_initialized_3: \initialized(&result->protocol); */
 /*@ assert scalar_frames_3: context.numSessions==count && sessions[0].protocol==first && sessions[0].timestamp==stamp; */
 /*@ assert pointer_frame_3: context.sessions==sessions; */
 /*@ assert unused_unread_3: !\initialized(&context.running) && !\initialized(&context.netContext) && !\initialized(&sessions[0].privateInterface); */
 result=natCreateSession(&context);
 /*@ assert repeat_member_3: \exists integer j; 0<=j<count && result==&sessions[j]; */
 }
 {
 context.numSessions=4;uint_t count=context.numSessions;Ipv4Protocol first=sessions[0].protocol;systime_t stamp=sessions[0].timestamp;
 result=natCreateSession(&context);
 /*@ assert occupied_member_4: \exists integer j; 0<=j<count && result==&sessions[j]; */
 /*@ assert occupied_valid_4: \valid_read(result); */
 /*@ assert occupied_initialized_4: \initialized(&result->protocol); */
 /*@ assert scalar_frames_4: context.numSessions==count && sessions[0].protocol==first && sessions[0].timestamp==stamp; */
 /*@ assert pointer_frame_4: context.sessions==sessions; */
 /*@ assert unused_unread_4: !\initialized(&context.running) && !\initialized(&context.netContext) && !\initialized(&sessions[0].privateInterface); */
 result=natCreateSession(&context);
 /*@ assert repeat_member_4: \exists integer j; 0<=j<count && result==&sessions[j]; */
 }
}
