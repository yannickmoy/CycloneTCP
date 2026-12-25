#include "lldp/lldp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check the enabled management operation
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed delay domain");
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;error_t result;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=lldpMgmtSetTxDelay(NULL,value,TRUE);
 /*@ assert callee_null: result==ERROR_WRITE_FAILED; */
 result=lldpMgmtSetTxDelay(&context+1,0,TRUE);
 /*@ assert callee_wrong_value_no_context_read: result==ERROR_WRONG_VALUE; */
 result=lldpMgmtSetTxDelay(&context+1,LLDP_MIN_TX_DELAY,FALSE);
 /*@ assert callee_validate_no_context_read: result==NO_ERROR; */
 result=lldpSetTxDelay(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=lldpSetTxDelay(&context,0);
 /*@ assert zero_rejected: result==ERROR_WRONG_VALUE; */
 /*@ assert field_unwritten: !\initialized(&context.txDelay); */
 result=lldpSetTxDelay(&context,UINT32_MAX);
 /*@ assert maximum_rejected: result==ERROR_WRONG_VALUE; */
 /*@ assert still_unwritten: !\initialized(&context.txDelay); */
 if(value<LLDP_MIN_TX_DELAY) result=lldpSetTxDelay(&context,value);
 else if(value>LLDP_MAX_TX_DELAY) result=lldpSetTxDelay(&context,value);
 else result=lldpSetTxDelay(&context,value);
 /*@ assert exact_code: result==(LLDP_MIN_TX_DELAY<=value<=LLDP_MAX_TX_DELAY ? NO_ERROR : ERROR_WRONG_VALUE); */
 /*@ assert stored_if_valid: LLDP_MIN_TX_DELAY<=value<=LLDP_MAX_TX_DELAY ==> context.txDelay==value && \initialized(&context.txDelay); */
 result=lldpSetTxDelay(&context,LLDP_MIN_TX_DELAY);
 /*@ assert minimum: result==NO_ERROR && context.txDelay==LLDP_MIN_TX_DELAY; */
 result=lldpSetTxDelay(&context,LLDP_MAX_TX_DELAY);
 /*@ assert maximum: result==NO_ERROR && context.txDelay==LLDP_MAX_TX_DELAY; */
 result=lldpSetTxDelay(&context,LLDP_MAX_TX_DELAY+1);
 /*@ assert preserved_on_rejection: result==ERROR_WRONG_VALUE && context.txDelay==LLDP_MAX_TX_DELAY; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert ports_unwritten: !\initialized(&context.ports); */
 /*@ assert interface_unwritten: !\initialized(&context.interface); */
}
