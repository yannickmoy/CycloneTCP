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
 error=natStart(NULL);
 /*@ assert null_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert null_running_unwritten: !\initialized(&context.running); */
 {
 bool_t old=0;context.running=old;
 error=natStart(&context);
 /*@ assert zero_result: error==(old==0?NO_ERROR:ERROR_ALREADY_RUNNING); */
 /*@ assert zero_running: context.running==(old==0?TRUE:old); */
 /*@ assert zero_initialized: \initialized(&context.running); */
 /*@ assert zero_count_unread: !\initialized(&context.numSessions); */
 /*@ assert zero_sessions_unread: !\initialized(&context.sessions); */
 error=natStart(&context);
 /*@ assert zero_repeat_error: error==ERROR_ALREADY_RUNNING; */
 /*@ assert zero_repeat_running: context.running==(old==0?TRUE:old); */
 }
 {
 bool_t old=Frama_C_interval(INT_MIN,-1);context.running=old;
 error=natStart(&context);
 /*@ assert negative_result: error==(old==0?NO_ERROR:ERROR_ALREADY_RUNNING); */
 /*@ assert negative_running: context.running==(old==0?TRUE:old); */
 /*@ assert negative_initialized: \initialized(&context.running); */
 /*@ assert negative_count_unread: !\initialized(&context.numSessions); */
 /*@ assert negative_sessions_unread: !\initialized(&context.sessions); */
 error=natStart(&context);
 /*@ assert negative_repeat_error: error==ERROR_ALREADY_RUNNING; */
 /*@ assert negative_repeat_running: context.running==(old==0?TRUE:old); */
 }
 {
 bool_t old=Frama_C_interval(1,INT_MAX);context.running=old;
 error=natStart(&context);
 /*@ assert positive_result: error==(old==0?NO_ERROR:ERROR_ALREADY_RUNNING); */
 /*@ assert positive_running: context.running==(old==0?TRUE:old); */
 /*@ assert positive_initialized: \initialized(&context.running); */
 /*@ assert positive_count_unread: !\initialized(&context.numSessions); */
 /*@ assert positive_sessions_unread: !\initialized(&context.sessions); */
 error=natStart(&context);
 /*@ assert positive_repeat_error: error==ERROR_ALREADY_RUNNING; */
 /*@ assert positive_repeat_running: context.running==(old==0?TRUE:old); */
 }
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert public_unread: !\initialized(&context.publicInterface); */
}
