#include "modbus/modbus_client_misc.c"
void proofEvaGeneratedEntry(void) {
 ModbusClientContext context;
 uint8_t *p = modbusClientGetRequestPdu(&context);
 /*@ assert correct_offset: p == context.requestAdu + sizeof(ModbusHeader); */
 /*@ assert unwritten_payload: !\initialized(p); */
 /*@ assert unwritten_length: !\initialized(&context.requestAduLen); */
}
