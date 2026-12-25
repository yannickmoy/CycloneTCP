#include "nts/nts_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(_OS_PORT_NONE_H) || NET_RTOS_SUPPORT != DISABLED
#error Requires actual no-RTOS timeout branch and clock
#endif
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;
 systime_t stamp=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t timeout=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.timestamp=stamp;context.timeout=timeout;systemTicks=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=ntsClientCheckNtsKeTimeout(&context);
 /*@ assert status_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK; */
 /*@ assert input_frame: context.timestamp==stamp && context.timeout==timeout; */
 /*@ assert state_unwritten: !\initialized(&context.state); */
 /*@ assert socket_unwritten: !\initialized(&context.ntsKeSocket); */
 /*@ assert tls_unwritten: !\initialized(&context.tlsContext); */
 systemTicks=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error=ntsClientCheckNtsKeTimeout(&context);
 /*@ assert repeat_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK; */
 /*@ assert repeat_frame: context.timestamp==stamp && context.timeout==timeout; */
}
