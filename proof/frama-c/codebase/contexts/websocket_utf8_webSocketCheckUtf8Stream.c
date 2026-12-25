#include "web_socket/web_socket_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
#include <stdint.h>
_Static_assert(WEB_SOCKET_SUPPORT==ENABLED && sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed profile");
void proofEvaGeneratedEntry(void) {
 WebSocketUtf8Context empty,fresh;
 bool_t e=webSocketCheckUtf8Stream(NULL,NULL,0,SIZE_MAX);
 /*@ assert null_empty: e==TRUE; */
 e=webSocketCheckUtf8Stream(&empty,NULL,0,0);
 /*@ assert empty_result: e==TRUE; */
 /*@ assert empty_unwritten: !\initialized(&empty.utf8CharIndex) && !\initialized(&empty.utf8CharSize) && !\initialized(&empty.utf8CodePoint); */
 fresh.utf8CharIndex=0;fresh.utf8CharSize=0;uint8_t bad=0x80;
 e=webSocketCheckUtf8Stream(&fresh,&bad,1,0);
 /*@ assert invalid_lead: e==FALSE && fresh.utf8CharIndex==UINT_MAX; */
 /*@ assert rejected_unwritten: !\initialized(&fresh.utf8CodePoint); */
 fresh.utf8CharIndex=2;fresh.utf8CharSize=UINT_MAX;bad=0x41;
 e=webSocketCheckUtf8Stream(&fresh,&bad,1,SIZE_MAX);
 /*@ assert invalid_continuation: e==FALSE && fresh.utf8CharIndex==2 && fresh.utf8CharSize==UINT_MAX; */
 /*@ assert continuation_unwritten: !\initialized(&fresh.utf8CodePoint); */
 uint8_t bytes[6];
 bytes[0]=(uint8_t)Frama_C_interval(0,255);
 bytes[1]=(uint8_t)Frama_C_interval(0,255);
 bytes[2]=(uint8_t)Frama_C_interval(0,255);
 bytes[3]=(uint8_t)Frama_C_interval(0,255);
 bytes[4]=(uint8_t)Frama_C_interval(0,255);
 bytes[5]=(uint8_t)Frama_C_interval(0,255);
 uint_t initialIndex=(uint_t)Frama_C_interval(0,3);
 uint_t initialSize=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 uint32_t initialPoint=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 size_t remaining=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 WebSocketUtf8Context state;
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,1,remaining);
 /*@ assert bool_1: e==FALSE || e==TRUE; */
 /*@ assert state_1: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_1: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,2,remaining);
 /*@ assert bool_2: e==FALSE || e==TRUE; */
 /*@ assert state_2: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_2: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,3,remaining);
 /*@ assert bool_3: e==FALSE || e==TRUE; */
 /*@ assert state_3: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_3: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,4,remaining);
 /*@ assert bool_4: e==FALSE || e==TRUE; */
 /*@ assert state_4: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_4: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,5,remaining);
 /*@ assert bool_5: e==FALSE || e==TRUE; */
 /*@ assert state_5: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_5: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
 state.utf8CharIndex=initialIndex;state.utf8CharSize=initialSize;state.utf8CodePoint=initialPoint;
 e=webSocketCheckUtf8Stream(&state,bytes,6,remaining);
 /*@ assert bool_6: e==FALSE || e==TRUE; */
 /*@ assert state_6: e==TRUE ==> state.utf8CharIndex<=3; */
 /*@ assert initialized_6: \initialized(&state.utf8CharIndex) && \initialized(&state.utf8CharSize) && \initialized(&state.utf8CodePoint); */
}
