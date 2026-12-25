#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint_t output;
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 context.reinitDelay = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetReinitDelay(&context, &output);
 lldpMgmtGetReinitDelay(&context, &context.reinitDelay);
 lldpMgmtGetReinitDelay(&context, &context.numPorts);
#endif
 lldpMgmtGetReinitDelay(&context, NULL);
 lldpMgmtGetReinitDelay(NULL, &output);
 lldpMgmtGetReinitDelay(NULL, NULL);
 lldpMgmtGetReinitDelay(&context+1, NULL);
 lldpMgmtGetReinitDelay(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
