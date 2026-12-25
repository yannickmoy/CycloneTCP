#include "modbus/modbus_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(error_t)==4 && (error_t)-1>0 && sizeof(ModbusExceptionCode)==4 && (ModbusExceptionCode)-1>0,"Reviewed unsigned 32-bit enum profile");
void proofEvaGeneratedEntry(void) {
 error_t status=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 ModbusExceptionCode result=modbusServerTranslateExceptionCode(status);
 /*@ assert arbitrary_mapping: result == (status == ERROR_INVALID_FUNCTION_CODE ? 1 : status == ERROR_INVALID_ADDRESS ? 2 : status == ERROR_INVALID_VALUE ? 3 : status == ERROR_DEVICE_BUSY ? 6 : 4); */
 /*@ assert bounded_set: result == 1 || result == 2 || result == 3 || result == 4 || result == 6; */
 result=modbusServerTranslateExceptionCode(ERROR_INVALID_FUNCTION_CODE);
 /*@ assert function_exception: result == 1; */
 result=modbusServerTranslateExceptionCode(ERROR_INVALID_ADDRESS);
 /*@ assert address_exception: result == 2; */
 result=modbusServerTranslateExceptionCode(ERROR_INVALID_VALUE);
 /*@ assert value_exception: result == 3; */
 result=modbusServerTranslateExceptionCode(ERROR_DEVICE_BUSY);
 /*@ assert busy_exception: result == 6; */
 result=modbusServerTranslateExceptionCode(NO_ERROR);
 /*@ assert success_status_maps_to_failure: result == 4; */
 result=modbusServerTranslateExceptionCode(ERROR_OUT_OF_MEMORY);
 /*@ assert other_named_error_maps_to_failure: result == 4; */
 result=modbusServerTranslateExceptionCode(UINT32_MAX);
 /*@ assert unnamed_maximum_maps_to_failure: result == 4; */
}
