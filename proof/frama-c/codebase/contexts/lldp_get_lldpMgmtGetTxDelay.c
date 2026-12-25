#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint_t output;
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 context.txDelay = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetTxDelay(&context, &output);
 lldpMgmtGetTxDelay(&context, &context.txDelay);
 lldpMgmtGetTxDelay(&context, &context.numPorts);
#endif
 lldpMgmtGetTxDelay(&context, NULL);
 lldpMgmtGetTxDelay(NULL, &output);
 lldpMgmtGetTxDelay(NULL, NULL);
 lldpMgmtGetTxDelay(&context+1, NULL);
 lldpMgmtGetTxDelay(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
