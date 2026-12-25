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
 if(value < LLDP_MIN_MSG_TX_INTERVAL)
   lldpMgmtSetMsgTxInterval(&context, value, commit);
 else if(value > LLDP_MAX_MSG_TX_INTERVAL)
   lldpMgmtSetMsgTxInterval(&context, value, commit);
 else if(commit < 0)
   lldpMgmtSetMsgTxInterval(&context, value, commit);
 else if(commit == 0)
   lldpMgmtSetMsgTxInterval(&context, value, commit);
 else
   lldpMgmtSetMsgTxInterval(&context, value, commit);
 error_t error = lldpMgmtSetMsgTxInterval(NULL, value, commit);
 /*@ assert null_result: error == ERROR_WRITE_FAILED; */
 error = lldpMgmtSetMsgTxInterval(&context+1, LLDP_MIN_MSG_TX_INTERVAL-1, commit);
 /*@ assert low_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetMsgTxInterval(&context+1, LLDP_MAX_MSG_TX_INTERVAL+1, commit);
 /*@ assert high_error: error == ERROR_WRONG_VALUE; */
 error = lldpMgmtSetMsgTxInterval(&context+1, LLDP_MIN_MSG_TX_INTERVAL, 0);
 /*@ assert validate_without_storage: error == NO_ERROR; */
 error = lldpMgmtSetMsgTxInterval(&context, LLDP_MIN_MSG_TX_INTERVAL, 1);
 /*@ assert minimum: error == NO_ERROR && context.msgTxInterval == LLDP_MIN_MSG_TX_INTERVAL; */
 /*@ assert all_flags: \forall integer k; 0 <= k < 3 ==> ports[k].somethingChangedLocal == TRUE; */
 error = lldpMgmtSetMsgTxInterval(&context, LLDP_MAX_MSG_TX_INTERVAL, -1);
 /*@ assert maximum: error == NO_ERROR && context.msgTxInterval == LLDP_MAX_MSG_TX_INTERVAL; */
 lldpMgmtSetMsgTxInterval(&context, LLDP_MIN_MSG_TX_INTERVAL, 0);
 /*@ assert validation_preserves: context.msgTxInterval == LLDP_MAX_MSG_TX_INTERVAL; */
 lldpMgmtSetMsgTxInterval(&context, LLDP_MIN_MSG_TX_INTERVAL-1, 1);
 /*@ assert invalid_preserves: context.msgTxInterval == LLDP_MAX_MSG_TX_INTERVAL; */
 lldpMgmtSetMsgTxInterval(&empty, LLDP_MIN_MSG_TX_INTERVAL, 1);
 /*@ assert empty_value: empty.msgTxInterval == LLDP_MIN_MSG_TX_INTERVAL; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
 /*@ assert untouched_port_payload: !\initialized(&ports[0].txInfo.data[0]); */
}
