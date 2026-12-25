#include "modbus/modbus_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);
 context.transactionId=saved;
 NetInterface interface;
 error_t error=modbusClientBindToInterface(NULL,&interface+1);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 error=modbusClientBindToInterface(&context,NULL);
 /*@ assert null_interface_stored: error == NO_ERROR && context.interface == \null; */
 /*@ assert field_initialized: \initialized(&context.interface); */
 error=modbusClientBindToInterface(&context,&interface);
 /*@ assert live_pointer_stored: error == NO_ERROR && context.interface == &interface; */
 /*@ assert pointee_unwritten: !\initialized(&interface.netContext); */
 error=modbusClientBindToInterface(&context,&interface+1);
 /*@ assert one_past_stored: error == NO_ERROR && context.interface == &interface+1; */
 /*@ assert transaction_preserved: context.transactionId == saved; */
 /*@ assert payload_unwritten: !\initialized(&context.requestAdu[0]); */
}
