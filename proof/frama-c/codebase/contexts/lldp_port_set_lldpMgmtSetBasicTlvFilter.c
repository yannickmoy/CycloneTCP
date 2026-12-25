#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context, empty, invalid;
 LldpPortEntry ports[2];
 context.numPorts = 2; context.ports = ports;
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 uint8_t value = Frama_C_unsigned_long_long_interval(0, UINT8_MAX);
 bool_t commit = Frama_C_interval(INT_MIN, INT_MAX);
 error_t error;
 if(index == 0 || index > 2) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
 else {
  if(index == 1) {
    if(commit < 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
    else if(commit == 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
    else if(commit > 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
  }
  else if(index == 2) {
    if(commit < 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
    else if(commit == 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
    else if(commit > 0) lldpMgmtSetBasicTlvFilter(&context, index, value, commit);
  }
 }

 error = lldpMgmtSetBasicTlvFilter(&context, 1, 0, 1);
 /*@ assert first: error == NO_ERROR && ports[0].basicTlvFilter == 0; */
 /*@ assert flags: ports[0].somethingChangedLocal == TRUE && ports[1].somethingChangedLocal == TRUE; */
 error = lldpMgmtSetBasicTlvFilter(&context, 2, 255, -1);
 /*@ assert second: error == NO_ERROR && ports[1].basicTlvFilter == LLDP_BASIC_TLV_FILTER_ALL; */
 error = lldpMgmtSetBasicTlvFilter(&context, 1, 255, 0);
 /*@ assert validation: error == NO_ERROR && ports[0].basicTlvFilter == 0; */
 error = lldpMgmtSetBasicTlvFilter(&context+1, 0, value, commit);
 /*@ assert zero_one_past: error == ERROR_INVALID_PORT; */
 empty.numPorts = 0;
 error = lldpMgmtSetBasicTlvFilter(&empty, 1, value, commit);
 /*@ assert empty: error == ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 error = lldpMgmtSetBasicTlvFilter(&context, 3, value, commit);
 /*@ assert high: error == ERROR_INVALID_PORT; */

 error = lldpMgmtSetBasicTlvFilter(NULL, index, value, commit);
 /*@ assert null: error == ERROR_WRITE_FAILED; */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
}
