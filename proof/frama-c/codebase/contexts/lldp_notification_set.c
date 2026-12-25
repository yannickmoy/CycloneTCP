#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpAgentContext empty;
 LldpPortEntry ports[2];
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 bool_t value = Frama_C_interval(INT_MIN, INT_MAX);
 bool_t commit = Frama_C_interval(INT_MIN, INT_MAX);
 error_t error;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.numPorts = 2;
 context.ports = ports;
 if(index == 0)
   lldpMgmtSetNotificationEnable(&context, index, value, commit);
 else if(index == 1) {
   if(commit < 0) lldpMgmtSetNotificationEnable(&context, index, value, commit);
   else if(commit == 0) lldpMgmtSetNotificationEnable(&context, index, value, commit);
   else lldpMgmtSetNotificationEnable(&context, index, value, commit);
 } else if(index == 2) {
   if(commit < 0) lldpMgmtSetNotificationEnable(&context, index, value, commit);
   else if(commit == 0) lldpMgmtSetNotificationEnable(&context, index, value, commit);
   else lldpMgmtSetNotificationEnable(&context, index, value, commit);
 } else
   lldpMgmtSetNotificationEnable(&context, index, value, commit);
 error = lldpMgmtSetNotificationEnable(&context, 1, INT_MIN, 1);
 /*@ assert first_value: error == NO_ERROR && ports[0].notificationEnable == INT_MIN; */
 error = lldpMgmtSetNotificationEnable(&context, 2, INT_MAX, -1);
 /*@ assert second_value: error == NO_ERROR && ports[1].notificationEnable == INT_MAX; */
 error = lldpMgmtSetNotificationEnable(&context, 1, INT_MAX, 0);
 /*@ assert validation_preserves: error == NO_ERROR && ports[0].notificationEnable == INT_MIN; */
 error = lldpMgmtSetNotificationEnable(&context, 0, value, commit);
 /*@ assert zero_preserves: error == ERROR_INVALID_PORT && ports[0].notificationEnable == INT_MIN; */
 error = lldpMgmtSetNotificationEnable(&context+1, 0, value, commit);
 /*@ assert zero_one_past: error == ERROR_INVALID_PORT; */
 empty.numPorts = 0;
 error = lldpMgmtSetNotificationEnable(&empty, 1, value, commit);
 /*@ assert empty_table: error == ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 error = lldpMgmtSetNotificationEnable(&context, 3, value, commit);
 /*@ assert high_index: error == ERROR_INVALID_PORT; */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
#endif
 error = lldpMgmtSetNotificationEnable(NULL, index, value, commit);
 /*@ assert null_context: error == ERROR_WRITE_FAILED; */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
}
