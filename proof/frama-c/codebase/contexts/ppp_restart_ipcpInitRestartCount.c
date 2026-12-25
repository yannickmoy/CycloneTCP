#include "ppp/ipcp.c"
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
 /*@ assert counter_unwritten: !\initialized(&context->ipcpFsm.restartCounter); */
 ipcpInitRestartCount(context,value);
 /*@ assert exact_counter: context->ipcpFsm.restartCounter==value; */
 /*@ assert counter_initialized: \initialized(&context->ipcpFsm.restartCounter); */
 /*@ assert unwritten_ipcpFsm_state: !\initialized(&context->ipcpFsm.state); */
 /*@ assert unwritten_ipcpFsm_failureCounter: !\initialized(&context->ipcpFsm.failureCounter); */
 /*@ assert unwritten_ipcpFsm_timestamp: !\initialized(&context->ipcpFsm.timestamp); */
 /*@ assert unwritten_timeout: !\initialized(&context->timeout); */
 /*@ assert unwritten_interface: !\initialized(&context->interface); */
 /*@ assert unwritten_lcpFsm_restartCounter: !\initialized(&context->lcpFsm.restartCounter); */
 /*@ assert unwritten_ipv6cpFsm_restartCounter: !\initialized(&context->ipv6cpFsm.restartCounter); */
 context->ipcpFsm.state=marker;context->ipcpFsm.failureCounter=marker;
 ipcpInitRestartCount(context,0);
 /*@ assert repeat_0: context->ipcpFsm.restartCounter==0; */
 ipcpInitRestartCount(context,UINT32_MAX);
 /*@ assert repeat_1: context->ipcpFsm.restartCounter==UINT32_MAX; */
 ipcpInitRestartCount(context,value);
 /*@ assert repeat_2: context->ipcpFsm.restartCounter==value; */
 /*@ assert preserved_ipcpFsm_state: context->ipcpFsm.state==marker; */
 /*@ assert preserved_ipcpFsm_failureCounter: context->ipcpFsm.failureCounter==marker; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
}
