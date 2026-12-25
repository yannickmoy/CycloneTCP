#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpAgentContext empty;
 LldpPortEntry ports[2];
 uint32_t output;
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.numPorts = 2;
 context.ports = ports;
 ports[0].statsTLVsUnrecognizedTotal = (uint32_t) Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 ports[1].statsTLVsUnrecognizedTotal = (uint32_t) Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 if(index == 0)
   lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, index, &output);
 else if(index == 1)
   lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, index, &output);
 else if(index == 2)
   lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, index, &output);
 else
   lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, index, &output);
 lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, 1, &output);
 lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, 1, &ports[0].statsTLVsUnrecognizedTotal);
 lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, 1, &ports[1].statsTLVsUnrecognizedTotal);
  lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, 1, &context.numPorts);
 context.numPorts = 2;
 error_t error = lldpMgmtGetStatsTLVsUnrecognizedTotal(&context+1, 0, &output+1);
 /*@ assert zero_index: error == ERROR_INVALID_PORT; */
 empty.numPorts = 0;
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(&empty, 1, &output+1);
 /*@ assert empty_table: error == ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, 3, &output+1);
 /*@ assert high_index: error == ERROR_INVALID_PORT; */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
#else
 error_t error;
#endif
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(&context, index, NULL);
 /*@ assert null_output: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(NULL, index, &output);
 /*@ assert null_context: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(NULL, index, NULL);
 /*@ assert both_null: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(&context+1, index, NULL);
 /*@ assert one_past_context: error == ERROR_READ_FAILED; */
 error = lldpMgmtGetStatsTLVsUnrecognizedTotal(NULL, index, &output+1);
 /*@ assert one_past_output: error == ERROR_READ_FAILED; */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
}
