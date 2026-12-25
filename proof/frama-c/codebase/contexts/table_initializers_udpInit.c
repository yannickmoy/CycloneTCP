#include "core/udp.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 NetContext object;
 error_t error=udpInit(&object);
 /*@ assert fresh_success: error == NO_ERROR; */
 /*@ assert fresh_initialized: \initialized(((unsigned char *)object.udpCallbackTable)+(0 .. sizeof(object.udpCallbackTable)-1)); */
 /*@ assert fresh_zero: \forall integer i; 0 <= i < sizeof(object.udpCallbackTable) ==> ((unsigned char *)object.udpCallbackTable)[i] == 0; */
 /*@ assert fresh_frame: !\initialized(&object.running); */
 Frama_C_make_unknown((char *)object.udpCallbackTable,sizeof(object.udpCallbackTable));
 error=udpInit(&object);
 /*@ assert arbitrary_success: error == NO_ERROR; */
 /*@ assert arbitrary_initialized: \initialized(((unsigned char *)object.udpCallbackTable)+(0 .. sizeof(object.udpCallbackTable)-1)); */
 /*@ assert arbitrary_zero: \forall integer i; 0 <= i < sizeof(object.udpCallbackTable) ==> ((unsigned char *)object.udpCallbackTable)[i] == 0; */
 /*@ assert arbitrary_frame: !\initialized(&object.running); */
 error=udpInit(&object);
 /*@ assert repeated_success: error == NO_ERROR; */
 /*@ assert repeated_initialized: \initialized(((unsigned char *)object.udpCallbackTable)+(0 .. sizeof(object.udpCallbackTable)-1)); */
 /*@ assert repeated_zero: \forall integer i; 0 <= i < sizeof(object.udpCallbackTable) ==> ((unsigned char *)object.udpCallbackTable)[i] == 0; */
 /*@ assert repeated_frame: !\initialized(&object.running); */
}
