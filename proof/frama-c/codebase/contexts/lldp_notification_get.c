#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpAgentContext empty;
 LldpPortEntry ports[2];
 bool_t output;
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.numPorts = 2;
 context.ports = ports;
 ports[0].notificationEnable = Frama_C_interval(INT_MIN, INT_MAX);
 ports[1].notificationEnable = Frama_C_interval(INT_MIN, INT_MAX);
 if(index == 0)
   lldpMgmtGetNotificationEnable(&context, index, &output);
 else if(index == 1)
   lldpMgmtGetNotificationEnable(&context, index, &output);
 else if(index == 2)
   lldpMgmtGetNotificationEnable(&context, index, &output);
 else
   lldpMgmtGetNotificationEnable(&context, index, &output);
 lldpMgmtGetNotificationEnable(&context, 1, &ports[0].notificationEnable);
 lldpMgmtGetNotificationEnable(&context, 1, &ports[1].notificationEnable);
 lldpMgmtGetNotificationEnable(&context, 1, &context.running);
 error_t error = lldpMgmtGetNotificationEnable(&context, 0, NULL);
 /*@ assert zero_null_output: error == ERROR_INVALID_PORT; */
 error = lldpMgmtGetNotificationEnable(&context+1, 0, NULL);
 /*@ assert zero_one_past: error == ERROR_INVALID_PORT; */
 empty.numPorts = 0;
 error = lldpMgmtGetNotificationEnable(&empty, 1, NULL);
 /*@ assert empty_table: error == ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 error = lldpMgmtGetNotificationEnable(&context, 3, NULL);
 /*@ assert high_null_output: error == ERROR_INVALID_PORT; */
 error = lldpMgmtGetNotificationEnable(&context, 3, &output+1);
 /*@ assert high_one_past_output: error == ERROR_INVALID_PORT; */
 error = lldpMgmtGetNotificationEnable(NULL, index, NULL);
 /*@ assert null_context: error == ERROR_WRITE_FAILED; */
 error = lldpMgmtGetNotificationEnable(NULL, index, &output+1);
 /*@ assert null_context_companion: error == ERROR_WRITE_FAILED; */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
#else
 error_t error = lldpMgmtGetNotificationEnable(NULL, index, NULL);
 /*@ assert disabled: error == ERROR_READ_FAILED; */
#endif
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
}
