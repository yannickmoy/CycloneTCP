/* Eva entry for lldpGetNextTlv: every length 0..500, every cursor (also past the
   end), every header. Header byte 1 is enumerated: all cells of one parity hold
   the same value v, the other cells any byte, and the cursor has the matching
   parity. Only the two header bytes are read, so no case is lost. */
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_tlv.h"
extern volatile int lldpAny;
static LldpDataUnit unit;
/* Repeat the first n bytes over the whole buffer. */
static void spread(size_t n)
{
   for(; n < sizeof(unit.data); n *= 2)
      memcpy(unit.data + n, unit.data, n <= sizeof(unit.data) - n ? n : sizeof(unit.data) - n);
}
static void call(size_t pos)
{
   LldpTlv tlv;                      /* deliberately uninitialized output */
   size_t length = (size_t) lldpAny;
   if(length > sizeof(unit.data)) return;
   unit.length = length;
   unit.pos = pos;
   lldpGetNextTlv(&unit, &tlv);
}
void lldpNextEntry(void)
{
   uint_t v, parity;
   size_t pos = (size_t) lldpAny;
   unit.data[0] = (uint8_t) lldpAny;
   spread(1);
   if(pos >= sizeof(unit.data) - 1) call(pos);   /* no complete header */
   parity = 1;
   {
      for(v = 0; v < 512; v++)   /* v & 1 is the high length bit of the other byte */
      {
         uint_t k = (uint_t) lldpAny;
         unit.data[parity] = (uint8_t) (v / 2);
         unit.data[1 - parity] = (uint8_t) (2 * (unsigned) (lldpAny & 127) + v % 2);
         spread(2);
         if(k < sizeof(unit.data) / 2)
         {
            pos = 2 * k + (1 - parity);
            if(pos < sizeof(unit.data) - 1) call(pos);
         }
      }
   }
}
