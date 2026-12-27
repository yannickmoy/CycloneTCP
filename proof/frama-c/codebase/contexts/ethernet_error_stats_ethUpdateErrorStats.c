#include "core/ethernet_misc.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
NetInterface interface;
 error_t other=Frama_C_interval((-2147483647-1),-1);
 if(other!=ERROR_INVALID_ADDRESS && other!=ERROR_WRONG_IDENTIFIER && other!=ERROR_INVALID_LENGTH && other!=ERROR_WRONG_CHECKSUM && other!=ERROR_INVALID_PROTOCOL){
  ethUpdateErrorStats((NetInterface*)0,other);
 }
 /*@ assert untouched_ignored: !\initialized(&interface.ifStats.inDiscards); */
 interface.ifStats.inDiscards=4294967295U;
 ethUpdateErrorStats(&interface,ERROR_INVALID_ADDRESS);
 /*@ assert wrapped: interface.ifStats.inDiscards==0; */
 /*@ assert partial_discards: !\initialized(&interface.ifStats.inErrors) && !\initialized(&interface.ifStats.inUnknownProtos); */
 ethUpdateErrorStats(&interface,ERROR_WRONG_IDENTIFIER);
 /*@ assert discard_pair: interface.ifStats.inDiscards==1; */
 interface.ifStats.inErrors=4294967294U;
 uint32_t oldErrors=interface.ifStats.inErrors;
 ethUpdateErrorStats(&interface,ERROR_INVALID_LENGTH);
 /*@ assert first_error: interface.ifStats.inErrors==(uint32_t)(oldErrors+1); */
 ethUpdateErrorStats(&interface,ERROR_WRONG_CHECKSUM);
 /*@ assert second_error: interface.ifStats.inErrors==(uint32_t)(oldErrors+2); */
 interface.ifStats.inUnknownProtos=4294967295U;
 ethUpdateErrorStats(&interface,ERROR_INVALID_PROTOCOL);
 /*@ assert protocol_wrap: interface.ifStats.inUnknownProtos==0; */
 /*@ assert unrelated: !\initialized(&interface.netContext); */
 
}
