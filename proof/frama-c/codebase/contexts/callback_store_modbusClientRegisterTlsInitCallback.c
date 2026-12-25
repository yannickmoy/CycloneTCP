#include "modbus/modbus_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
error_t proofCallbackA(ModbusClientContext *context, TlsContext *tlsContext);
error_t proofCallbackB(ModbusClientContext *context, TlsContext *tlsContext);
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);context.transactionId=saved;
 ModbusClientTlsInitCallback callback=Frama_C_interval(0,1) ? proofCallbackA : proofCallbackB;
 error_t error=modbusClientRegisterTlsInitCallback(NULL,callback);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert old_field_unwritten: !\initialized(&context.tlsInitCallback); */
 error=modbusClientRegisterTlsInitCallback(&context,NULL);
 /*@ assert null_callback_stored: error == NO_ERROR && context.tlsInitCallback == \null; */
 error=modbusClientRegisterTlsInitCallback(&context,callback);
 /*@ assert selected_callback_stored: error == NO_ERROR && context.tlsInitCallback == callback; */
 /*@ assert callback_initialized: \initialized(&context.tlsInitCallback); */
 error=modbusClientRegisterTlsInitCallback(&context,proofCallbackB);
 /*@ assert replacement_stored: error == NO_ERROR && context.tlsInitCallback == proofCallbackB; */
 /*@ assert marker_preserved: context.transactionId == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.requestAdu[0]); */
}
