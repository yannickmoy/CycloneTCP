#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint_t output;
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 context.msgTxHold = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetMsgTxHold(&context, &output);
 lldpMgmtGetMsgTxHold(&context, &context.msgTxHold);
 lldpMgmtGetMsgTxHold(&context, &context.numPorts);
#endif
 lldpMgmtGetMsgTxHold(&context, NULL);
 lldpMgmtGetMsgTxHold(NULL, &output);
 lldpMgmtGetMsgTxHold(NULL, NULL);
 lldpMgmtGetMsgTxHold(&context+1, NULL);
 lldpMgmtGetMsgTxHold(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
