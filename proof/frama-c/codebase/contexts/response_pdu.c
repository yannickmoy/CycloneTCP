#include "modbus/modbus_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(ModbusHeader)==7 && MODBUS_MAX_ADU_SIZE==260,"Reviewed PDU extent");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;ModbusClientConnection connection;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 uint8_t *p=modbusServerGetResponsePdu(&box.connection);
 /*@ assert exact_pointer: p==box.connection.responseAdu+7; */
 /*@ assert payload_readable: \valid_read(p+(0..252)); */
 /*@ assert payload_writable: \valid(p+(0..252)); */
 /*@ assert payload_unwritten: !\initialized(p); */
 /*@ assert payload_tail_unwritten: !\initialized(p+252); */
 uint8_t byte=Frama_C_interval(0,255);
 p[0]=byte;p[252]=byte;
 uint8_t *q=modbusServerGetResponsePdu(&box.connection);
 /*@ assert repeat_pointer: p==q; */
 /*@ assert first_preserved: q[0]==byte; */
 /*@ assert last_preserved: q[252]==byte; */
 /*@ assert header_unwritten: !\initialized(&box.connection.responseAdu[0]); */
 /*@ assert payload_middle_unwritten: !\initialized(q+1); */
 /*@ assert request_unwritten: !\initialized(&box.connection.requestAdu[0]); */
 /*@ assert length_unwritten: !\initialized(&box.connection.responseAduLen); */
 /*@ assert context_unwritten: !\initialized(&box.connection.context); */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
