#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint8_t)==1,"Reviewed size_t and octet domains");
void proofEvaGeneratedEntry(void) {
 const size_t readonly=0;error_t e=mqttSerializeString(NULL,0,(size_t *)&readonly,NULL,0);
 /*@ assert readonly_error: e==ERROR_BUFFER_OVERFLOW && readonly==0; */
 size_t pos=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX-2),old=pos;
 e=mqttSerializeString(NULL,0,&pos,NULL,0);
 /*@ assert full_position_error: e==ERROR_BUFFER_OVERFLOW && pos==old; */
 pos=0;size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX-2);
 e=mqttSerializeString(NULL,0,&pos,NULL,length);
 /*@ assert full_length_error: e==ERROR_BUFFER_OVERFLOW && pos==0; */
 pos=SIZE_MAX;e=mqttSerializeString(NULL,0,&pos,NULL,0);
 /*@ assert wrapped_position_error: e==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX; */
 pos=0;e=mqttSerializeString(NULL,0,&pos,NULL,SIZE_MAX);
 /*@ assert wrapped_length_error: e==ERROR_BUFFER_OVERFLOW && pos==0; */
 uint8_t out[16],source[8];pos=1;
 source[0]=(uint8_t)Frama_C_interval(0,255);source[1]=(uint8_t)Frama_C_interval(0,255);
 e=mqttSerializeString(out,16,&pos,source,2);
 /*@ assert copy_status: e==NO_ERROR && pos==5; */
 /*@ assert copy_header: out[1]==0 && out[2]==2; */
 /*@ assert copy_bytes: out[3]==source[0] && out[4]==source[1]; */
 /*@ assert untouched: !\initialized(&out[0]) && !\initialized(&out[5]); */
 uint8_t header_source[4];pos=0;
 e=mqttSerializeString(header_source,4,&pos,header_source,2);
 /*@ assert header_source_status: e==NO_ERROR && pos==4; */
 /*@ assert header_source_bytes: header_source[0]==0 && header_source[1]==2 && header_source[2]==0 && header_source[3]==2; */
 pos=6;e=mqttSerializeString(out,16,&pos,source+8,0);
 /*@ assert zero_length: e==NO_ERROR && pos==8 && out[6]==0 && out[7]==0; */
 pos=8;e=mqttSerializeString(out,SIZE_MAX,&pos,out+1,4);
 /*@ assert disjoint_slices: e==NO_ERROR && pos==14; */
 /*@ assert copied_slice: out[10]==0 && out[11]==2 && out[12]==source[0] && out[13]==source[1]; */
}
