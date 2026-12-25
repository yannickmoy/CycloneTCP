#include "igmp/igmp_common.c"
void proofDecodeWrongZero(void) {
 uint32_t value=igmpDecodeFloatingPointValue(0);
 /*@ assert true_nonzero: value == 128; */
 /*@ assert wrong_zero: value == 0; */
}
