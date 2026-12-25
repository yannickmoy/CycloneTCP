#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpAgentContext empty;
 LldpPortEntry ports[2];
 LldpAdminStatus output;
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 context.numPorts = 2;
 context.ports = ports;
 ports[0].adminStatus = (LldpAdminStatus) Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 ports[1].adminStatus = (LldpAdminStatus) Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 if(index == 0)
   lldpMgmtGetAdminStatus(&context, index, &output);
 else if(index == 1)
   lldpMgmtGetAdminStatus(&context, index, &output);
 else if(index == 2)
   lldpMgmtGetAdminStatus(&context, index, &output);
 else
   lldpMgmtGetAdminStatus(&context, index, &output);
 lldpMgmtGetAdminStatus(&context, 1, &output);
 lldpMgmtGetAdminStatus(&context, 1, &ports[0].adminStatus);
 lldpMgmtGetAdminStatus(&context, 1, &ports[1].adminStatus);
 
 error_t error = lldpMgmtGetAdminStatus(&context+1, 0, &output+1);
 /*@ assert zero_index: error == ERROR_INVALID_PORT; */
 empty.numPorts = 0;
 error = lldpMgmtGetAdminStatus(&empty, 1, &output+1);
 /*@ assert empty_table: error == ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 error = lldpMgmtGetAdminStatus(&context, 3, &output+1);
 /*@ assert high_index: error == ERROR_INVALID_PORT; */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
#else
 error_t error;
#endif
 error = lldpMgmtGetAdminStatus(&context, index, NULL);
 /*@ assert null_output: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetAdminStatus(NULL, index, &output);
 /*@ assert null_context: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetAdminStatus(NULL, index, NULL);
 /*@ assert both_null: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetAdminStatus(&context+1, index, NULL);
 /*@ assert one_past_context: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetAdminStatus(NULL, index, &output+1);
 /*@ assert one_past_output: error == ERROR_READ_FAILED; */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
}
