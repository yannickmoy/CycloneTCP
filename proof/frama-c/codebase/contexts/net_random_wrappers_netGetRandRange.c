#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint32_t)==4 && sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(((NetContext*)0)->randState.s)==36,"Reviewed context fields");
void proofEvaGeneratedEntry(void) {
 NetContext context;
 bool_t running=Frama_C_interval(INT_MIN,INT_MAX);context.running=running;
 uint32_t minimum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t maximum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t result=netGetRandRange(&context,minimum,minimum);
 /*@ assert equal_bounds: result==minimum; */
 /*@ assert fallback_unwritten: !\initialized(&context.randState.s[0]) && !\initialized(&context.entropy); */
 result=netGetRandRange(&context,UINT32_MAX,0);
 /*@ assert reversed_bounds: result==UINT32_MAX; */
 /*@ assert reversed_unwritten: !\initialized(&context.randState.s[35]) && !\initialized(&context.entropy); */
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
 uint32_t entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.entropy=entropy;
 if(maximum<minimum)result=netGetRandRange(&context,minimum,maximum);
 else if(maximum==minimum)result=netGetRandRange(&context,minimum,maximum);
 else if(minimum==0 && maximum==UINT32_MAX)result=netGetRandRange(&context,minimum,maximum);
 else result=netGetRandRange(&context,minimum,maximum);
 /*@ assert exact_fallback: maximum<=minimum ==> result==minimum; */
 /*@ assert interval: maximum>minimum ==> minimum<=result<=maximum; */
 /*@ assert result_initialized: \initialized(&result); */
 /*@ assert state_initialized: \initialized(context.randState.s + (0 .. 35)); */
 /*@ assert entropy_frame: context.entropy==entropy; */
 /*@ assert running_frame: context.running==running; */
 /*@ assert pointer_unwritten: !\initialized(&context.interfaces); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
}
