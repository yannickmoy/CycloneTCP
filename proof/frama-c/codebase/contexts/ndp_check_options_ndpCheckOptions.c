#include "ipv6/ndp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(NdpOption)==2 && sizeof(size_t)==8,"Reviewed option header and size width");
void proofEvaGeneratedEntry(void) {
 uint8_t bytes[24];error_t e;
 e=ndpCheckOptions(NULL,0);
 /*@ assert zero: e==NO_ERROR; */
 e=ndpCheckOptions(NULL,1);
 /*@ assert one: e==NO_ERROR; */
 e=ndpCheckOptions(bytes+24,1);
 /*@ assert one_past: e==NO_ERROR; */
 bytes[1]=0;e=ndpCheckOptions(bytes,2);
 /*@ assert zero_length: e==ERROR_INVALID_OPTION; */
 /*@ assert type_unwritten: !\initialized(&bytes[0]); */
 bytes[1]=(uint8_t)Frama_C_interval(1,255);e=ndpCheckOptions(bytes,2);
 /*@ assert truncated_accepted: e==NO_ERROR; */
 /*@ assert type_still_unwritten: !\initialized(&bytes[0]); */
 bytes[1]=1;bytes[9]=1;bytes[17]=1;e=ndpCheckOptions(bytes,24);
 /*@ assert three: e==NO_ERROR; */
 bytes[17]=0;e=ndpCheckOptions(bytes,24);
 /*@ assert third_zero: e==ERROR_INVALID_OPTION; */
 /*@ assert frame: bytes[1]==1 && bytes[9]==1 && bytes[17]==0; */
 /*@ assert payload_unwritten: !\initialized(bytes+2) && !\initialized(bytes+10) && !\initialized(bytes+18); */
 bytes[1]=(uint8_t)Frama_C_interval(0,255);bytes[9]=(uint8_t)Frama_C_interval(0,255);bytes[17]=(uint8_t)Frama_C_interval(0,255);
 e=ndpCheckOptions(bytes,24);
 /*@ assert status_domain: e==NO_ERROR || e==ERROR_INVALID_OPTION; */
}
