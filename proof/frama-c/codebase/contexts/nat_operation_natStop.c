#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(USE_NO_RTOS) || NAT_TRACE_LEVEL >= 4
#error Requires recorded no-RTOS profile without INFO output
#endif
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && sizeof(Ipv4Protocol)==4,"Reviewed integer layout");
void proofEvaGeneratedEntry(void) {
 NetContext net;NatContext context;context.netContext=&net;
 error_t error;
 error=natStop(NULL);
 /*@ assert null_error: error==ERROR_INVALID_PARAMETER; */
 context.running=FALSE;error=natStop(&context);
 /*@ assert stopped_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert count_unread: !\initialized(&context.numSessions); */
 /*@ assert sessions_unread: !\initialized(&context.sessions); */
 context.running=-1;context.numSessions=0;error=natStop(&context);
 /*@ assert empty_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert empty_sessions_unread: !\initialized(&context.sessions); */
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=0;
 bool_t old=0;context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert zero_0_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_0_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert zero_0_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert zero_0_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert zero_0_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert zero_0_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_0_count_preserved: context.numSessions==count; */
 /*@ assert zero_0_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=1;
 bool_t old=0;context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert zero_1_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_1_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert zero_1_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert zero_1_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert zero_1_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert zero_1_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_1_count_preserved: context.numSessions==count; */
 /*@ assert zero_1_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=2;
 bool_t old=0;context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert zero_2_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_2_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert zero_2_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert zero_2_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert zero_2_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert zero_2_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_2_count_preserved: context.numSessions==count; */
 /*@ assert zero_2_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=3;
 bool_t old=0;context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert zero_3_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_3_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert zero_3_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert zero_3_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert zero_3_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert zero_3_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_3_count_preserved: context.numSessions==count; */
 /*@ assert zero_3_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=4;
 bool_t old=0;context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert zero_4_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_4_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert zero_4_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert zero_4_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert zero_4_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert zero_4_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert zero_4_count_preserved: context.numSessions==count; */
 /*@ assert zero_4_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=0;
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert negative_0_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_0_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert negative_0_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert negative_0_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert negative_0_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert negative_0_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_0_count_preserved: context.numSessions==count; */
 /*@ assert negative_0_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=1;
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert negative_1_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_1_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert negative_1_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert negative_1_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert negative_1_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert negative_1_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_1_count_preserved: context.numSessions==count; */
 /*@ assert negative_1_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=2;
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert negative_2_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_2_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert negative_2_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert negative_2_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert negative_2_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert negative_2_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_2_count_preserved: context.numSessions==count; */
 /*@ assert negative_2_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=3;
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert negative_3_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_3_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert negative_3_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert negative_3_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert negative_3_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert negative_3_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_3_count_preserved: context.numSessions==count; */
 /*@ assert negative_3_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=4;
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert negative_4_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_4_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert negative_4_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert negative_4_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert negative_4_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert negative_4_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert negative_4_count_preserved: context.numSessions==count; */
 /*@ assert negative_4_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=0;
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert positive_0_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_0_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert positive_0_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert positive_0_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert positive_0_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert positive_0_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_0_count_preserved: context.numSessions==count; */
 /*@ assert positive_0_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=1;
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert positive_1_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_1_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert positive_1_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert positive_1_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert positive_1_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert positive_1_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_1_count_preserved: context.numSessions==count; */
 /*@ assert positive_1_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=2;
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert positive_2_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_2_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert positive_2_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert positive_2_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert positive_2_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert positive_2_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_2_count_preserved: context.numSessions==count; */
 /*@ assert positive_2_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=3;
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert positive_3_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_3_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert positive_3_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert positive_3_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert positive_3_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert positive_3_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_3_count_preserved: context.numSessions==count; */
 /*@ assert positive_3_pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=4;
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;uint_t count=context.numSessions;
 error=natStop(&context);
 /*@ assert positive_4_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_4_reset: \forall integer j; old!=0 && 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert positive_4_initialized: \forall integer j; old!=0 && 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert positive_4_other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert positive_4_suffix_unwritten: \forall integer j; (old==0 || count<=j) && 0<=j<4 ==> !\initialized(&sessions[j].protocol); */
 error=natStop(&context);
 /*@ assert positive_4_repeat_ok: error==NO_ERROR && context.running==FALSE; */
 /*@ assert positive_4_count_preserved: context.numSessions==count; */
 /*@ assert positive_4_pointer_preserved: context.sessions==sessions; */
 }
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
