#include "ppp/pap.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && TRACE_LEVEL_INFO==4,"Reviewed uint32 fields and INFO threshold");
void proofEvaGeneratedEntry(void) {
 PppContext context;
 error_t result=papAbortAuth(&context);
 /*@ assert initial_status: result==NO_ERROR; */
 /*@ assert initial_local: context.papFsm.localState==PAP_STATE_0_INITIAL; */
 /*@ assert initial_peer: context.papFsm.peerState==PAP_STATE_0_INITIAL; */
 /*@ assert local_initialized: \initialized(&context.papFsm.localState); */
 /*@ assert peer_initialized: \initialized(&context.papFsm.peerState); */
 /*@ assert counter_unwritten: !\initialized(&context.papFsm.restartCounter); */
 /*@ assert timestamp_unwritten: !\initialized(&context.papFsm.timestamp); */
 /*@ assert interface_unwritten: !\initialized(&context.interface); */
 uint_t marker=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.papFsm.localState=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.papFsm.peerState=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.papFsm.restartCounter=marker;context.papFsm.timestamp=marker;context.timeout=marker;
 result=papAbortAuth(&context);
 /*@ assert repeat_status: result==NO_ERROR; */
 /*@ assert reset_both: context.papFsm.localState==PAP_STATE_0_INITIAL && context.papFsm.peerState==PAP_STATE_0_INITIAL; */
 /*@ assert metadata_preserved: context.papFsm.restartCounter==marker && context.papFsm.timestamp==marker && context.timeout==marker; */
 /*@ assert unrelated_unwritten: !\initialized(&context.localAuthDone); */
}
