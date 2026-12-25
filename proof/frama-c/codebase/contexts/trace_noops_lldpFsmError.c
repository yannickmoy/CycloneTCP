#include "lldp/lldp_fsm.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TRACE_LEVEL>=2
#error Expected current low-trace profile
#endif
_Static_assert(TRACE_LEVEL_ERROR==2 && TRACE_LEVEL_DEBUG==5 && sizeof(size_t)==8,"Reviewed trace levels and size_t");
void proofEvaGeneratedEntry(void){
 LldpAgentContext context;
 lldpFsmError(NULL);
 /*@ assert null_returns: \true; */
 lldpFsmError(&context);
 /*@ assert unwritten: !\initialized(&context.busy) && !\initialized(&context.ports); */
 lldpFsmError(&context+1);
 /*@ assert one_past_returns: !\initialized(&context.numPorts); */
 bool_t marker=Frama_C_interval(INT_MIN,INT_MAX);context.busy=marker;
 lldpFsmError(&context);
 /*@ assert preserved: context.busy==marker; */
 const LldpAgentContext readonly;
 lldpFsmError((LldpAgentContext *)&readonly);
 /*@ assert readonly_preserved: !\initialized(&readonly.busy); */
}
