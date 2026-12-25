#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
void proofEvaGeneratedEntry(void) {
 NatContext context;NetContext net;NatSession sessions[2];NatPortForwardingRule rules[2];
 natDeinit(NULL);
 context.netContext=&net;
 natDeinit(&context);
 /*@ assert detached: net.natContext==\null; */
 /*@ assert detach_initialized: \initialized(&net.natContext); */
 /*@ assert cleared: \forall integer j; 0<=j<sizeof(NatContext) ==> ((char *)&context)[j]==0; */
 /*@ assert initialized_bytes: \initialized((char *)&context + (0 .. sizeof(NatContext)-1)); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert session_unwritten: !\initialized(&sessions[0].protocol); */
 /*@ assert rule_unwritten: !\initialized(&rules[0].protocol); */
 context.netContext=&net;context.sessions=sessions;context.portForwardingRules=rules;
 context.numSessions=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.running=Frama_C_interval(INT32_MIN,INT32_MAX);
 net.natContext=Frama_C_interval(0,1)?&context:NULL;
 natDeinit(&context);
 /*@ assert repeat_detached: net.natContext==\null; */
 /*@ assert repeat_cleared: \forall integer j; 0<=j<sizeof(NatContext) ==> ((char *)&context)[j]==0; */
 /*@ assert repeat_initialized: \initialized((char *)&context + (0 .. sizeof(NatContext)-1)); */
 /*@ assert table_frames: !\initialized(&sessions[0].protocol) && !\initialized(&rules[0].protocol); */
}
