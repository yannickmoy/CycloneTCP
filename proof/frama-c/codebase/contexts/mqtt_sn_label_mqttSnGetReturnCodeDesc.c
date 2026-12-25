#include "mqtt_sn/mqtt_sn_debug.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint16_t)==2,"Reviewed input domain");
void proofEvaGeneratedEntry(void) {
 const char *result;
 result=mqttSnGetReturnCodeDesc(0);
 /*@ assert pointer_0: result==mqttSnReturnCodeLabel[0]; */
 /*@ assert text_0: result[0]==65 && result[1]==99 && result[2]==99 && result[3]==101 && result[4]==112 && result[5]==116 && result[6]==101 && result[7]==100 && result[8]==0; */
 /*@ assert readable_0: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_0: \initialized(result+(0 .. 8)); */
 result=mqttSnGetReturnCodeDesc(1);
 /*@ assert pointer_1: result==mqttSnReturnCodeLabel[1]; */
 /*@ assert text_1: result[0]==82 && result[1]==101 && result[2]==106 && result[3]==101 && result[4]==99 && result[5]==116 && result[6]==101 && result[7]==100 && result[8]==58 && result[9]==32 && result[10]==99 && result[11]==111 && result[12]==110 && result[13]==103 && result[14]==101 && result[15]==115 && result[16]==116 && result[17]==105 && result[18]==111 && result[19]==110 && result[20]==0; */
 /*@ assert readable_1: \valid_read(result+(0 .. 20)); */
 /*@ assert initialized_1: \initialized(result+(0 .. 20)); */
 result=mqttSnGetReturnCodeDesc(2);
 /*@ assert pointer_2: result==mqttSnReturnCodeLabel[2]; */
 /*@ assert text_2: result[0]==82 && result[1]==101 && result[2]==106 && result[3]==101 && result[4]==99 && result[5]==116 && result[6]==101 && result[7]==100 && result[8]==58 && result[9]==32 && result[10]==105 && result[11]==110 && result[12]==118 && result[13]==97 && result[14]==108 && result[15]==105 && result[16]==100 && result[17]==32 && result[18]==116 && result[19]==111 && result[20]==112 && result[21]==105 && result[22]==99 && result[23]==32 && result[24]==73 && result[25]==68 && result[26]==0; */
 /*@ assert readable_2: \valid_read(result+(0 .. 26)); */
 /*@ assert initialized_2: \initialized(result+(0 .. 26)); */
 result=mqttSnGetReturnCodeDesc(3);
 /*@ assert pointer_3: result==mqttSnReturnCodeLabel[3]; */
 /*@ assert text_3: result[0]==82 && result[1]==101 && result[2]==106 && result[3]==101 && result[4]==99 && result[5]==116 && result[6]==101 && result[7]==100 && result[8]==58 && result[9]==32 && result[10]==110 && result[11]==111 && result[12]==116 && result[13]==32 && result[14]==115 && result[15]==117 && result[16]==112 && result[17]==112 && result[18]==111 && result[19]==114 && result[20]==116 && result[21]==101 && result[22]==100 && result[23]==0; */
 /*@ assert readable_3: \valid_read(result+(0 .. 23)); */
 /*@ assert initialized_3: \initialized(result+(0 .. 23)); */
 uint16_t code=Frama_C_interval(4,65535);
 result=mqttSnGetReturnCodeDesc(code);
 /*@ assert arbitrary_unknown: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 /*@ assert unknown_readable: \valid_read(result+(0 .. 7)); */
 /*@ assert unknown_initialized: \initialized(result+(0 .. 7)); */
 result=mqttSnGetReturnCodeDesc(UINT16_MAX);
 /*@ assert maximum_unknown: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
}
