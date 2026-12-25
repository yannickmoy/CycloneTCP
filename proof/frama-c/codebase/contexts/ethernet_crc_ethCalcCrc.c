#include "core/ethernet_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8,"Reviewed counter/length widths");
void proofEvaGeneratedEntry(void) {
 uint8_t buffer[6];uint32_t result;
 result=ethCalcCrc(NULL,0);
 /*@ assert null_zero: result==0; */
 result=ethCalcCrc(buffer+6,0);
 /*@ assert one_past_zero: result==0; */
 uint8_t b1=(uint8_t)Frama_C_interval(0,255);buffer[1]=b1;
 uint8_t b2=(uint8_t)Frama_C_interval(0,255);buffer[2]=b2;
 uint8_t b3=(uint8_t)Frama_C_interval(0,255);buffer[3]=b3;
 uint8_t b4=(uint8_t)Frama_C_interval(0,255);buffer[4]=b4;
 size_t length=(size_t)Frama_C_interval(0,4);result=ethCalcCrc(buffer+1,length);
 /*@ assert initialized_result: \initialized(&result); */
 /*@ assert dynamic_zero: length==0 ==> result==0; */
 /*@ assert input_frame: buffer[1]==b1 && buffer[2]==b2 && buffer[3]==b3 && buffer[4]==b4; */
 /*@ assert prefix_unwritten: !\initialized(&buffer[0]); */
 /*@ assert suffix_unwritten: !\initialized(&buffer[5]); */
 static const uint8_t zero[1]={0};result=ethCalcCrc(zero,1);
 /*@ assert zero_byte_crc: result==0xD202EF8D; */
}
