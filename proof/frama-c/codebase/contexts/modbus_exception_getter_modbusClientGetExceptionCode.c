#include "modbus/modbus_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(ModbusExceptionCode)==4 && (ModbusExceptionCode)-1>0,"Reviewed uint32 exception-code domain");
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;ModbusExceptionCode output;error_t result;
 result=modbusClientGetExceptionCode(NULL,NULL);
 /*@ assert both_null: result==ERROR_INVALID_PARAMETER; */
 result=modbusClientGetExceptionCode(&context,NULL);
 /*@ assert null_output: result==ERROR_INVALID_PARAMETER; */
 /*@ assert source_unread: !\initialized(&context.exceptionCode); */
 result=modbusClientGetExceptionCode(&context+1,NULL);
 /*@ assert one_past_context: result==ERROR_INVALID_PARAMETER; */
 result=modbusClientGetExceptionCode(NULL,&output+1);
 /*@ assert one_past_output: result==ERROR_INVALID_PARAMETER; */
 result=modbusClientGetExceptionCode(NULL,&output);
 /*@ assert null_context: result==ERROR_INVALID_PARAMETER; */
 /*@ assert output_unwritten: !\initialized(&output); */
 ModbusExceptionCode value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.exceptionCode=value;
 result=modbusClientGetExceptionCode(&context,&output);
 /*@ assert copied: result==NO_ERROR && output==value; */
 /*@ assert initialized: \initialized(&output); */
 /*@ assert source_frame: context.exceptionCode==value; */
 result=modbusClientGetExceptionCode(&context,&context.exceptionCode);
 /*@ assert self_alias: result==NO_ERROR && context.exceptionCode==value; */
 /*@ assert unrelated_unread: !\initialized(&context.socket); */
}
