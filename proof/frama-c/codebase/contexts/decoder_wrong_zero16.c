#include "mld/mld_common.c"
void proofDecodeWrongZero(void) {
 uint32_t value=mldDecodeFloatingPointValue16(0);
 /*@ assert true_nonzero: value == 32768; */
 /*@ assert wrong_zero: value == 0; */
}
