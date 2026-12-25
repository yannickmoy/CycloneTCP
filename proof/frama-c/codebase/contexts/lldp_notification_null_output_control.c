/* Negative contract control: a valid selected port needs writable output. */
#include "lldp/lldp_mgmt.c"
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpPortEntry port;
 context.numPorts = 1;
 context.ports = &port;
 port.notificationEnable = TRUE;
 lldpMgmtGetNotificationEnable(&context, 1, NULL);
}
