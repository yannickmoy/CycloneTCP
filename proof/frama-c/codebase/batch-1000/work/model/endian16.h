/* Byte swap with its value (Common/cpu_endian.c). */
#include "cpu_endian.h"
/*@ logic integer be16(integer v) = (v % 256) * 256 + v / 256; */
/*@ terminates \true; exits \false; assigns \result \from value; ensures \result == be16(value); */ uint16_t swapInt16(uint16_t value);
/*@ terminates \true; exits \false; assigns \result \from value; */ uint32_t swapInt32(uint32_t value);
