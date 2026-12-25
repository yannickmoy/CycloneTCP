#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.notificationInterval = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetNotificationInterval(&context, &output);
 lldpMgmtGetNotificationInterval(&context, &context.notificationInterval);
 lldpMgmtGetNotificationInterval(&context, &context.numPorts);
#endif
 lldpMgmtGetNotificationInterval(&context, NULL);
 lldpMgmtGetNotificationInterval(NULL, &output);
 lldpMgmtGetNotificationInterval(NULL, NULL);
 lldpMgmtGetNotificationInterval(&context+1, NULL);
 lldpMgmtGetNotificationInterval(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
