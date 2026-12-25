#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4,"Reviewed integer layout");
void proofEvaGeneratedEntry(void) {
 NatContext context;NetContext net;NetInterface iface;
 NetInterface *value=Frama_C_interval(0,1)?&iface:&iface+1;
 error_t error=natSetPublicInterface(NULL,value);
 /*@ assert null_error: error==ERROR_INVALID_PARAMETER; */
 error=natSetPublicInterface(&context+1,NULL);
 /*@ assert onepast_unused: error==ERROR_INVALID_PARAMETER; */
 error=natSetPublicInterface(&context,NULL);
 /*@ assert missing_interface: error==ERROR_INVALID_PARAMETER; */
 /*@ assert count_unread: !\initialized(&context.numSessions); */
 /*@ assert net_unread: !\initialized(&context.netContext); */
 context.netContext=&net;context.numSessions=0;
 error=natSetPublicInterface(&context,value);
 /*@ assert empty_ok: error==NO_ERROR && context.publicInterface==value; */
 /*@ assert public_initialized: \initialized(&context.publicInterface); */
 /*@ assert empty_sessions_unread: !\initialized(&context.sessions); */
 {
 NatSession sessions[4];context.sessions=sessions;context.numSessions=Frama_C_interval(0,4);uint_t count=context.numSessions;
 error=natSetPublicInterface(&context,value);
 /*@ assert unwritten_ok: error==NO_ERROR && context.publicInterface==value; */
 /*@ assert unwritten_reset: \forall integer j; 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert unwritten_initialized: \forall integer j; 0<=j<count ==> \initialized(&sessions[j].protocol); */
 /*@ assert other_unwritten: !\initialized(&sessions[0].timestamp); */
 /*@ assert count_preserved: context.numSessions==count; */
 /*@ assert pointer_preserved: context.sessions==sessions; */
 }
 {
 NatSession sessions[4];context.sessions=sessions;
 Ipv4Protocol marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 sessions[0].protocol=marker;sessions[1].protocol=marker;sessions[2].protocol=marker;sessions[3].protocol=marker;
 context.numSessions=Frama_C_interval(0,4);uint_t count=context.numSessions;
 error=natSetPublicInterface(&context,value);
 /*@ assert marked_ok: error==NO_ERROR && context.publicInterface==value; */
 /*@ assert marked_reset: \forall integer j; 0<=j<count ==> sessions[j].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert marked_frame: \forall integer j; count<=j<4 ==> sessions[j].protocol==marker; */
 error=natSetPublicInterface(&context,value);
 /*@ assert repeat_ok: error==NO_ERROR && context.publicInterface==value; */
 /*@ assert repeat_frame: \forall integer j; count<=j<4 ==> sessions[j].protocol==marker; */
 }
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert interface_unread: !\initialized(&iface.netContext); */
 /*@ assert rules_unread: !\initialized(&context.portForwardingRules); */
}
