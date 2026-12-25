#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpAgentContext empty;
 LldpPortEntry ports[3];
 context.numPorts = 3;
 context.ports = ports;
 empty.numPorts = 0;
 uint_t value = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 bool_t commit = Frama_C_interval(INT_MIN, INT_MAX);
 if(value < LLDP_MIN_MSG_TX_HOLD)
   lldpMgmtSetMsgTxHold(&context, value, commit);
 else if(value > LLDP_MAX_MSG_TX_HOLD)
   lldpMgmtSetMsgTxHold(&context, value, commit);
 else if(commit < 0)
   lldpMgmtSetMsgTxHold(&context, value, commit);
 else if(commit == 0)
   lldpMgmtSetMsgTxHold(&context, value, commit);
 else
   lldpMgmtSetMsgTxHold(&context, value, commit);
 error_t error = lldpMgmtSetMsgTxHold(NULL, value, commit);
 /*@ assert null_result: error == ERROR_WRITE_FAILED; */
 error = lldpMgmtSetMsgTxHold(&context+1, LLDP_MIN_MSG_TX_HOLD-1, commit);
 /*@ assert low_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetMsgTxHold(&context+1, LLDP_MAX_MSG_TX_HOLD+1, commit);
 /*@ assert high_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetMsgTxHold(&context+1, LLDP_MIN_MSG_TX_HOLD, 0);
 /*@ assert validate_without_storage: error == NO_ERROR; */
 error = lldpMgmtSetMsgTxHold(&context, LLDP_MIN_MSG_TX_HOLD, 1);
 /*@ assert minimum: error == NO_ERROR && context.msgTxHold == LLDP_MIN_MSG_TX_HOLD; */
 /*@ assert all_flags: \forall integer k; 0 <= k < 3 ==> ports[k].somethingChangedLocal == TRUE; */
 error = lldpMgmtSetMsgTxHold(&context, LLDP_MAX_MSG_TX_HOLD, -1);
 /*@ assert maximum: error == NO_ERROR && context.msgTxHold == LLDP_MAX_MSG_TX_HOLD; */
 lldpMgmtSetMsgTxHold(&context, LLDP_MIN_MSG_TX_HOLD, 0);
 /*@ assert validation_preserves: context.msgTxHold == LLDP_MAX_MSG_TX_HOLD; */
 lldpMgmtSetMsgTxHold(&context, LLDP_MIN_MSG_TX_HOLD-1, 1);
 /*@ assert invalid_preserves: context.msgTxHold == LLDP_MAX_MSG_TX_HOLD; */
 lldpMgmtSetMsgTxHold(&empty, LLDP_MIN_MSG_TX_HOLD, 1);
 /*@ assert empty_value: empty.msgTxHold == LLDP_MIN_MSG_TX_HOLD; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
 /*@ assert untouched_port_payload: !\initialized(&ports[0].txInfo.data[0]); */
}
