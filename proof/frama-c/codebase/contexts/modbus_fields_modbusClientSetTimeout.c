#include "modbus/modbus_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);
 context.transactionId=saved;
 systime_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=modbusClientSetTimeout(NULL,value);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 error=modbusClientSetTimeout(&context,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && context.timeout == value; */
 /*@ assert field_initialized: \initialized(&context.timeout); */
 error=modbusClientSetTimeout(&context,0);
 /*@ assert zero_stored: error == NO_ERROR && context.timeout == 0; */
 error=modbusClientSetTimeout(&context,UINT32_MAX);
 /*@ assert maximum_stored: error == NO_ERROR && context.timeout == UINT32_MAX; */
 /*@ assert transaction_preserved: context.transactionId == saved; */
 /*@ assert payload_unwritten: !\initialized(&context.requestAdu[0]); */
}
