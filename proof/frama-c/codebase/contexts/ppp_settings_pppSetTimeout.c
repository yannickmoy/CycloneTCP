#include "ppp/ppp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed PPP scalar layout");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;PppContext context;NetContext net;
 systime_t timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=pppSetTimeout(NULL,timeout);
 /*@ assert null_rejected: error==ERROR_INVALID_PARAMETER; */
 interface.pppContext=NULL;
 error=pppSetTimeout(&interface,timeout);
 /*@ assert unconfigured_rejected: error==ERROR_NOT_CONFIGURED; */
 /*@ assert net_unwritten: !\initialized(&interface.netContext); */
 interface.netContext=&net+1;error=pppSetTimeout(&interface,timeout);
 /*@ assert onepast_net_ignored: error==ERROR_NOT_CONFIGURED; */
 interface.pppContext=&context;interface.netContext=&net;context.lcpFsm.restartCounter=marker;
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 error=pppSetTimeout(&interface,timeout);
 /*@ assert exact_timeout: error==NO_ERROR && context.timeout==timeout; */
 /*@ assert timeout_initialized: \initialized(&context.timeout); */
 error=pppSetTimeout(&interface,0);
 /*@ assert repeat_0: error==NO_ERROR && context.timeout==0; */
 error=pppSetTimeout(&interface,UINT32_MAX);
 /*@ assert repeat_1: error==NO_ERROR && context.timeout==UINT32_MAX; */
 /*@ assert counter_preserved: context.lcpFsm.restartCounter==marker; */
 /*@ assert ppp_pointer_preserved: interface.pppContext==&context; */
 /*@ assert net_pointer_preserved: interface.netContext==&net; */
 /*@ assert unwritten_context_interface: !\initialized(&context.interface); */
 /*@ assert unwritten_context_lcpFsm_state: !\initialized(&context.lcpFsm.state); */
 /*@ assert unwritten_interface_id: !\initialized(&interface.id); */
 /*@ assert unwritten_net_mutex: !\initialized(&net.mutex); */
}
