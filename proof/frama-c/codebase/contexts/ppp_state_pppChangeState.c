#include "ppp/ppp_fsm.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if PPP_TRACE_LEVEL >= 4
#error Reviewed ordinary branch excludes INFO logging
#endif
_Static_assert(sizeof(PppState)==4 && (PppState)-1>0 && sizeof(uint_t)==4 && TRACE_LEVEL_INFO==4,"Reviewed uint32 state and trace threshold");
void proofEvaGeneratedEntry(void) {
 PppFsm fsm;PppState value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 pppChangeState(&fsm,value);
 /*@ assert state_exact: fsm.state==value; */
 /*@ assert state_initialized: \initialized(&fsm.state); */
 /*@ assert identifier_unwritten: !\initialized(&fsm.identifier); */
 /*@ assert restart_unwritten: !\initialized(&fsm.restartCounter); */
 /*@ assert failure_unwritten: !\initialized(&fsm.failureCounter); */
 /*@ assert timestamp_unwritten: !\initialized(&fsm.timestamp); */
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);fsm.restartCounter=marker;fsm.failureCounter=marker;fsm.timestamp=marker;
 pppChangeState(&fsm,value);
 /*@ assert repeat_state: fsm.state==value; */
 /*@ assert marker_frames: fsm.restartCounter==marker && fsm.failureCounter==marker && fsm.timestamp==marker; */
}
