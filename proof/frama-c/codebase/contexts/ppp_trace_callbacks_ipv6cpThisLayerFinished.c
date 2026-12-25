#include "ppp/ipv6cp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing
#endif
_Static_assert(sizeof(uint_t)==4 && TRACE_LEVEL_INFO==4,"Reviewed fields and INFO threshold");
void proofEvaGeneratedEntry(void) {
 PppContext context;
 ipv6cpThisLayerFinished(NULL);
 /*@ assert null_returns: \true; */
 ipv6cpThisLayerFinished(&context);
 /*@ assert state_unwritten: !\initialized(&context.pppPhase); */
 /*@ assert pointer_unwritten: !\initialized(&context.interface); */
 ipv6cpThisLayerFinished(&context+1);
 /*@ assert one_past_returns: !\initialized(&context.timeout); */
 uint_t marker=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.timeout=marker;context.lcpFsm.restartCounter=marker;
 ipv6cpThisLayerFinished(&context);
 /*@ assert timeout_preserved: context.timeout==marker; */
 /*@ assert counter_preserved: context.lcpFsm.restartCounter==marker; */
 /*@ assert pointer_still_unwritten: !\initialized(&context.interface); */
 const PppContext readonly;
 ipv6cpThisLayerFinished((PppContext *)&readonly);
 /*@ assert readonly_preserved: !\initialized(&readonly.timeout); */
}
