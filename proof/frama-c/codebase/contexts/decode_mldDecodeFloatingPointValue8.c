#include "mld/mld_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint8_t code=Frama_C_interval(0,255);
 uint32_t value=mldDecodeFloatingPointValue8(code);
 /*@ assert bounds: 128 <= value <= 31744; */
 value=mldDecodeFloatingPointValue8(0);
 /*@ assert boundary_0: value == 128; */
 value=mldDecodeFloatingPointValue8(127);
 /*@ assert boundary_1: value == 31744; */
 value=mldDecodeFloatingPointValue8(128);
 /*@ assert boundary_2: value == 128; */
 value=mldDecodeFloatingPointValue8(255);
 /*@ assert boundary_3: value == 31744; */
}
