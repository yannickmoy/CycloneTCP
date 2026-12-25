#include "mld/mld_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint16_t code=Frama_C_interval(0,65535);
 uint32_t value=mldDecodeFloatingPointValue16(code);
 /*@ assert bounds: 32768 <= value <= 8387584; */
 value=mldDecodeFloatingPointValue16(0);
 /*@ assert boundary_0: value == 32768; */
 value=mldDecodeFloatingPointValue16(32767);
 /*@ assert boundary_1: value == 8387584; */
 value=mldDecodeFloatingPointValue16(32768);
 /*@ assert boundary_2: value == 32768; */
 value=mldDecodeFloatingPointValue16(65535);
 /*@ assert boundary_3: value == 8387584; */
}
