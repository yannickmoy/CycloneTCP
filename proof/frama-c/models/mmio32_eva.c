#include "proof/frama-c/models/mmio32.h"
#include <__fc_builtin.h>
/* Eva-only abstraction; entropy is analysis bookkeeping. */
uint32_t proofMmioRead32(volatile uint32_t *p) {
   return Frama_C_unsigned_int_interval(0, 0xffffffffU);
}
uint32_t proofMmioWrite32(volatile uint32_t *p, uint32_t value) {
   *p = value;
   return value;
}
