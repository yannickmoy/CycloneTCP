#include "cpu_endian.h"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEndianEntry(void) {
 swapInt16(Frama_C_unsigned_short_interval(0, UINT16_MAX));
 swapInt32(Frama_C_unsigned_int_interval(0, UINT32_MAX));
 swapInt64(Frama_C_unsigned_long_long_interval(0, UINT64_MAX));
}
