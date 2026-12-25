#include "core/ethernet.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 NetInterface object;
 error_t error=ethInit(&object);
 /*@ assert fresh_success: error == NO_ERROR; */
 /*@ assert fresh_initialized: \initialized(((unsigned char *)object.macAddrFilter)+(0 .. sizeof(object.macAddrFilter)-1)); */
 /*@ assert fresh_zero: \forall integer i; 0 <= i < sizeof(object.macAddrFilter) ==> ((unsigned char *)object.macAddrFilter)[i] == 0; */
 /*@ assert fresh_frame: !\initialized(&object.index); */
 Frama_C_make_unknown((char *)object.macAddrFilter,sizeof(object.macAddrFilter));
 error=ethInit(&object);
 /*@ assert arbitrary_success: error == NO_ERROR; */
 /*@ assert arbitrary_initialized: \initialized(((unsigned char *)object.macAddrFilter)+(0 .. sizeof(object.macAddrFilter)-1)); */
 /*@ assert arbitrary_zero: \forall integer i; 0 <= i < sizeof(object.macAddrFilter) ==> ((unsigned char *)object.macAddrFilter)[i] == 0; */
 /*@ assert arbitrary_frame: !\initialized(&object.index); */
 error=ethInit(&object);
 /*@ assert repeated_success: error == NO_ERROR; */
 /*@ assert repeated_initialized: \initialized(((unsigned char *)object.macAddrFilter)+(0 .. sizeof(object.macAddrFilter)-1)); */
 /*@ assert repeated_zero: \forall integer i; 0 <= i < sizeof(object.macAddrFilter) ==> ((unsigned char *)object.macAddrFilter)[i] == 0; */
 /*@ assert repeated_frame: !\initialized(&object.index); */
}
