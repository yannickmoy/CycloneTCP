#include "modbus/modbus_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);
 context.transactionId=saved;
 uint8_t value=Frama_C_interval(0,255);
 error_t error=modbusClientSetUnitId(NULL,value);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 error=modbusClientSetUnitId(&context,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && context.unitId == value; */
 /*@ assert field_initialized: \initialized(&context.unitId); */
 error=modbusClientSetUnitId(&context,0);
 /*@ assert zero_stored: error == NO_ERROR && context.unitId == 0; */
 error=modbusClientSetUnitId(&context,255);
 /*@ assert maximum_stored: error == NO_ERROR && context.unitId == 255; */
 /*@ assert transaction_preserved: context.transactionId == saved; */
 /*@ assert payload_unwritten: !\initialized(&context.requestAdu[0]); */
}
