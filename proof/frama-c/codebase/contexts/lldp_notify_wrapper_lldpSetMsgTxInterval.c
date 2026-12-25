#include "lldp/lldp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check enabled notifying setters
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned count/value domain");
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context,empty;LldpPortEntry ports[3];error_t result;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=lldpMgmtSetMsgTxInterval(NULL,value,TRUE);
 /*@ assert callee_null: result==ERROR_WRITE_FAILED; */
 result=lldpMgmtSetMsgTxInterval(&context+1,0,TRUE);
 /*@ assert callee_invalid: result==ERROR_WRONG_VALUE; */
 result=lldpMgmtSetMsgTxInterval(&context+1,LLDP_MIN_MSG_TX_INTERVAL,FALSE);
 /*@ assert callee_validation: result==NO_ERROR; */
 result=lldpSetMsgTxInterval(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=lldpSetMsgTxInterval(&context,0);
 /*@ assert invalid_without_metadata: result==ERROR_WRONG_VALUE; */
 /*@ assert count_unwritten: !\initialized(&context.numPorts); */
 /*@ assert field_unwritten: !\initialized(&context.msgTxInterval); */
 context.numPorts=3;context.ports=ports;empty.numPorts=0;
 if(value<LLDP_MIN_MSG_TX_INTERVAL)result=lldpSetMsgTxInterval(&context,value);
 else if(value>LLDP_MAX_MSG_TX_INTERVAL)result=lldpSetMsgTxInterval(&context,value);
 else result=lldpSetMsgTxInterval(&context,value);
 /*@ assert exact_code: result==(LLDP_MIN_MSG_TX_INTERVAL<=value<=LLDP_MAX_MSG_TX_INTERVAL ? NO_ERROR : ERROR_WRONG_VALUE); */
 /*@ assert symbolic_value: LLDP_MIN_MSG_TX_INTERVAL<=value<=LLDP_MAX_MSG_TX_INTERVAL ==> context.msgTxInterval==value; */
 /*@ assert symbolic_flags: LLDP_MIN_MSG_TX_INTERVAL<=value<=LLDP_MAX_MSG_TX_INTERVAL ==> (\forall integer k;0<=k<3 ==> ports[k].somethingChangedLocal==TRUE && \initialized(&ports[k].somethingChangedLocal)); */
 result=lldpSetMsgTxInterval(&context,LLDP_MIN_MSG_TX_INTERVAL);
 /*@ assert minimum: result==NO_ERROR && context.msgTxInterval==LLDP_MIN_MSG_TX_INTERVAL; */
 /*@ assert all_flags: \forall integer k;0<=k<3 ==> ports[k].somethingChangedLocal==TRUE && \initialized(&ports[k].somethingChangedLocal); */
 result=lldpSetMsgTxInterval(&context,LLDP_MAX_MSG_TX_INTERVAL);
 /*@ assert maximum: result==NO_ERROR && context.msgTxInterval==LLDP_MAX_MSG_TX_INTERVAL; */
 result=lldpSetMsgTxInterval(&context,LLDP_MAX_MSG_TX_INTERVAL+1);
 /*@ assert preserved_on_rejection: result==ERROR_WRONG_VALUE && context.msgTxInterval==LLDP_MAX_MSG_TX_INTERVAL; */
 result=lldpSetMsgTxInterval(&empty,LLDP_MIN_MSG_TX_INTERVAL);
 /*@ assert empty_value: result==NO_ERROR && empty.msgTxInterval==LLDP_MIN_MSG_TX_INTERVAL; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 empty.ports=NULL;result=lldpSetMsgTxInterval(&empty,LLDP_MAX_MSG_TX_INTERVAL);
 /*@ assert empty_null: result==NO_ERROR && empty.msgTxInterval==LLDP_MAX_MSG_TX_INTERVAL && empty.ports==\null; */
 empty.ports=ports+3;result=lldpSetMsgTxInterval(&empty,LLDP_MIN_MSG_TX_INTERVAL);
 /*@ assert empty_one_past: result==NO_ERROR && empty.msgTxInterval==LLDP_MIN_MSG_TX_INTERVAL && empty.ports==ports+3; */
 /*@ assert metadata: context.numPorts==3 && context.ports==ports; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert payload_unwritten: !\initialized(&ports[0].txInfo.data[0]); */
}
