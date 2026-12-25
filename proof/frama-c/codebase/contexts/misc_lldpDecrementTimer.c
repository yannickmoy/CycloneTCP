#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 uint_t x = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 lldpDecrementTimer(&x);
 x = 0;
 lldpDecrementTimer(&x);
 /*@ assert stays_zero: x == 0; */
 x = 1;
 lldpDecrementTimer(&x);
 /*@ assert reaches_zero: x == 0; */
 x = UINT_MAX;
 lldpDecrementTimer(&x);
 /*@ assert upper_boundary: x == UINT_MAX-1; */
}
