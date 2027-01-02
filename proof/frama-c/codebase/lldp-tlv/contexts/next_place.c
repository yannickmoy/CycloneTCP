/* Eva entry for lldpGetNextTlv: each cursor position on its own, so that the address of the value field is exact.
   Any unit length 0..size and any bytes; the last call covers every cursor at or past the end of the array. */
#include <stdint.h>
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_tlv.h"
#include <__fc_builtin.h>
static LldpDataUnit unit;
#define SIZE sizeof(unit.data)
static void call(size_t pos)
{
   LldpTlv tlv;                      /* deliberately uninitialized output */
   Frama_C_make_unknown((char *) unit.data, SIZE);
   unit.length = (size_t) Frama_C_interval(0, SIZE);
   unit.pos = pos;
   lldpGetNextTlv(&unit, &tlv);
}
void nextPlace(void)
{
   size_t pos;
   //@ loop unroll 600;
   for(pos = 0; pos < SIZE; pos++) call(pos);
   call((size_t) Frama_C_unsigned_long_interval(SIZE, SIZE_MAX));
}
