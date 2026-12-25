#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint_t value = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 bool_t commit = Frama_C_interval(INT_MIN, INT_MAX);
 if(value < LLDP_MIN_TX_DELAY)
 lldpMgmtSetTxDelay(&context, value, commit);
 else if(value > LLDP_MAX_TX_DELAY)
 lldpMgmtSetTxDelay(&context, value, commit);
 else if(commit < 0)
 lldpMgmtSetTxDelay(&context, value, commit);
 else if(commit == 0)
 lldpMgmtSetTxDelay(&context, value, commit);
 else
 lldpMgmtSetTxDelay(&context, value, commit);
 error_t error = lldpMgmtSetTxDelay(NULL, value, commit);
 /*@ assert null_result: error == ERROR_WRITE_FAILED; */
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 error = lldpMgmtSetTxDelay(&context+1, LLDP_MIN_TX_DELAY-1, commit);
 /*@ assert low_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetTxDelay(&context+1, LLDP_MAX_TX_DELAY+1, commit);
 /*@ assert high_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetTxDelay(&context+1, LLDP_MIN_TX_DELAY, 0);
 /*@ assert validate_without_storage: error == NO_ERROR; */
 error = lldpMgmtSetTxDelay(&context, LLDP_MIN_TX_DELAY, 1);
 /*@ assert minimum: error == NO_ERROR && context.txDelay == LLDP_MIN_TX_DELAY; */
 error = lldpMgmtSetTxDelay(&context, LLDP_MAX_TX_DELAY, -1);
 /*@ assert maximum: error == NO_ERROR && context.txDelay == LLDP_MAX_TX_DELAY; */
 lldpMgmtSetTxDelay(&context, LLDP_MIN_TX_DELAY, 0);
 /*@ assert validation_preserves: context.txDelay == LLDP_MAX_TX_DELAY; */
 lldpMgmtSetTxDelay(&context, LLDP_MIN_TX_DELAY-1, 1);
 /*@ assert invalid_preserves: context.txDelay == LLDP_MAX_TX_DELAY; */
#endif
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
