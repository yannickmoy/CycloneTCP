#include "nts/nts_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(_OS_PORT_NONE_H) || NET_RTOS_SUPPORT != DISABLED
#error Requires actual no-RTOS timeout branch and clock
#endif
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;
 systime_t start=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.startTime=start;
 systime_t limit=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timeout=limit;
 systime_t retryStart=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.retransmitStartTime=retryStart;
 systime_t retryLimit=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.retransmitTimeout=retryLimit;
 systemTicks=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=ntsClientCheckNtpTimeout(&context);
 /*@ assert status_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK || error==NO_ERROR; */
 /*@ assert retransmit_initialized: \initialized(&context.retransmitTimeout); */
 /*@ assert retry_state: error==NO_ERROR ==> context.state==NTS_CLIENT_STATE_NTP_SENDING && \initialized(&context.state) && \initialized(&context.timestamp); */
 /*@ assert retry_bound: error==NO_ERROR ==> context.retransmitTimeout <= NTS_CLIENT_MAX_NTP_RETRANSMIT_TIMEOUT; */
 /*@ assert no_retry_unwritten: error!=NO_ERROR ==> !\initialized(&context.state) && !\initialized(&context.timestamp); */
 /*@ assert no_retry_interval: error!=NO_ERROR ==> context.retransmitTimeout==retryLimit; */
 /*@ assert read_only_inputs: context.startTime==start && context.timeout==limit && context.retransmitStartTime==retryStart; */
 /*@ assert unused_unwritten: !\initialized(&context.tlsContext) && !\initialized(&context.ntsKeSocket); */
 systemTicks=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error=ntsClientCheckNtpTimeout(&context);
 /*@ assert repeat_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK || error==NO_ERROR; */
 /*@ assert repeat_initialized: \initialized(&context.retransmitTimeout); */
}
