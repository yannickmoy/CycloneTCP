#include "ppp/ipv6cp.c"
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
 /*@ assert counter_unwritten: !\initialized(&context->ipv6cpFsm.restartCounter); */
 ipv6cpInitRestartCount(context,value);
 /*@ assert exact_counter: context->ipv6cpFsm.restartCounter==value; */
 /*@ assert counter_initialized: \initialized(&context->ipv6cpFsm.restartCounter); */
 /*@ assert unwritten_ipv6cpFsm_state: !\initialized(&context->ipv6cpFsm.state); */
 /*@ assert unwritten_ipv6cpFsm_failureCounter: !\initialized(&context->ipv6cpFsm.failureCounter); */
 /*@ assert unwritten_ipv6cpFsm_timestamp: !\initialized(&context->ipv6cpFsm.timestamp); */
 /*@ assert unwritten_timeout: !\initialized(&context->timeout); */
 /*@ assert unwritten_interface: !\initialized(&context->interface); */
 /*@ assert unwritten_lcpFsm_restartCounter: !\initialized(&context->lcpFsm.restartCounter); */
 /*@ assert unwritten_ipcpFsm_restartCounter: !\initialized(&context->ipcpFsm.restartCounter); */
 context->ipv6cpFsm.state=marker;context->ipv6cpFsm.failureCounter=marker;
 ipv6cpInitRestartCount(context,0);
 /*@ assert repeat_0: context->ipv6cpFsm.restartCounter==0; */
 ipv6cpInitRestartCount(context,UINT32_MAX);
 /*@ assert repeat_1: context->ipv6cpFsm.restartCounter==UINT32_MAX; */
 ipv6cpInitRestartCount(context,value);
 /*@ assert repeat_2: context->ipv6cpFsm.restartCounter==value; */
 /*@ assert preserved_ipv6cpFsm_state: context->ipv6cpFsm.state==marker; */
 /*@ assert preserved_ipv6cpFsm_failureCounter: context->ipv6cpFsm.failureCounter==marker; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
}
