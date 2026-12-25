#include "proof/frama-c/models/snmp_boot_clock.h"
#include "sntp/sntp_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK) || NET_RTOS_SUPPORT != DISABLED
#error Requires pinned no-RTOS branch and clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(SntpClientState)==4 && (SntpClientState)-1>0,"Reviewed uint32 clock/state");
void proofEvaGeneratedEntry(void) {
 SntpClientContext context;
 systime_t start=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t retransmit=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t interval=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.startTime=start;context.timeout=timeout;context.retransmitStartTime=retransmit;context.retransmitTimeout=interval;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=sntpClientCheckTimeout(&context);
 /*@ assert status_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK || error==NO_ERROR; */
 /*@ assert sending_state: error==NO_ERROR ==> context.state==SNTP_CLIENT_STATE_SENDING; */
 /*@ assert state_initialization: error==NO_ERROR ==> \initialized(&context.state); */
 /*@ assert unmodified_unwritten: error!=NO_ERROR ==> !\initialized(&context.state); */
 /*@ assert error_interval: error!=NO_ERROR ==> context.retransmitTimeout==interval; */
 /*@ assert backoff: error==NO_ERROR ==> context.retransmitTimeout==((2*interval)%4294967296<SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT?(2*interval)%4294967296:SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT); */
 /*@ assert time_frames: context.startTime==start && context.timeout==timeout && context.retransmitStartTime==retransmit; */
 /*@ assert socket_unread: !\initialized(&context.socket); */
 SntpClientState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.state=state;context.retransmitTimeout=interval;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error=sntpClientCheckTimeout(&context);
 /*@ assert repeat_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK || error==NO_ERROR; */
 /*@ assert repeat_state: error==NO_ERROR ? context.state==SNTP_CLIENT_STATE_SENDING : context.state==state; */
 /*@ assert repeat_initialized: \initialized(&context.state); */
}
