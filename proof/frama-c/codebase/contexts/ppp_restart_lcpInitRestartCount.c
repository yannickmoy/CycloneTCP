#include "ppp/lcp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned counter profile");
_Static_assert(TRACE_LEVEL_INFO==4,"Reviewed INFO threshold");
#if PPP_TRACE_LEVEL >= 4
#error These controls require tracing below INFO
#endif
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;PppContext context;uint32_t right;} envelope;
 PppContext *context=&envelope.context;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 envelope.left=marker;envelope.right=marker;
 /*@ assert counter_unwritten: !\initialized(&context->lcpFsm.restartCounter); */
 lcpInitRestartCount(context,value);
 /*@ assert exact_counter: context->lcpFsm.restartCounter==value; */
 /*@ assert counter_initialized: \initialized(&context->lcpFsm.restartCounter); */
 /*@ assert unwritten_lcpFsm_state: !\initialized(&context->lcpFsm.state); */
 /*@ assert unwritten_lcpFsm_failureCounter: !\initialized(&context->lcpFsm.failureCounter); */
 /*@ assert unwritten_lcpFsm_timestamp: !\initialized(&context->lcpFsm.timestamp); */
 /*@ assert unwritten_timeout: !\initialized(&context->timeout); */
 /*@ assert unwritten_interface: !\initialized(&context->interface); */
 /*@ assert unwritten_ipcpFsm_restartCounter: !\initialized(&context->ipcpFsm.restartCounter); */
 /*@ assert unwritten_ipv6cpFsm_restartCounter: !\initialized(&context->ipv6cpFsm.restartCounter); */
 context->lcpFsm.state=marker;context->lcpFsm.failureCounter=marker;
 lcpInitRestartCount(context,0);
 /*@ assert repeat_0: context->lcpFsm.restartCounter==0; */
 lcpInitRestartCount(context,UINT32_MAX);
 /*@ assert repeat_1: context->lcpFsm.restartCounter==UINT32_MAX; */
 lcpInitRestartCount(context,value);
 /*@ assert repeat_2: context->lcpFsm.restartCounter==value; */
 /*@ assert preserved_lcpFsm_state: context->lcpFsm.state==marker; */
 /*@ assert preserved_lcpFsm_failureCounter: context->lcpFsm.failureCounter==marker; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
}
