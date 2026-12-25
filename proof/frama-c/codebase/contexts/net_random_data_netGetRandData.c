#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetContext context;
 uint8_t output[32];
 context.running=Frama_C_interval(INT_MIN,INT_MAX);
 netGetRandData(&context,NULL,0);
 /*@ assert zero_state_unwritten: !\initialized(&context.randState.s[0]); */
 /*@ assert zero_entropy_unwritten: !\initialized(&context.entropy); */
 context.randState.s[0]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[1]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[2]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[3]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[4]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[5]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[6]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[7]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[8]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[9]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[10]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[11]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[12]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[13]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[14]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[15]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[16]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[17]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[18]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[19]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[20]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[21]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[22]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[23]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[24]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[25]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[26]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[27]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[28]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[29]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[30]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[31]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[32]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[33]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[34]=(uint8_t)Frama_C_interval(0,255);
 context.randState.s[35]=(uint8_t)Frama_C_interval(0,255);
 context.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 size_t length=(size_t)Frama_C_interval(0,32);
 netGetRandData(&context,output,length);
 /*@ assert output_initialized: \initialized(output + (0 .. length - 1)); */
 /*@ assert state_initialized: \initialized(context.randState.s + (0 .. 35)); */
 /*@ assert entropy_initialized: \initialized(&context.entropy); */
 /*@ assert pointer_unwritten: !\initialized(&context.interfaces); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 unsigned offset=(unsigned)Frama_C_interval(0,35);
 size_t count=(size_t)Frama_C_interval(0,36-(int)offset);
 netGetRandData(&context,context.randState.s+offset,count);
 /*@ assert state_alias_initialized: \initialized(context.randState.s + (0 .. 35)); */
 netGetRandData(&context,(uint8_t *)&context.entropy,sizeof context.entropy);
 /*@ assert entropy_alias_initialized: \initialized(&context.entropy); */
 netGetRandData(&context,(uint8_t *)&context.running,sizeof context.running);
 /*@ assert running_alias_initialized: \initialized(&context.running); */
}
