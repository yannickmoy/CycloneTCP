/* Eva entry for lldpDecodeMgmtAddrTlv: every length 0..170 (the longest element the decoder can use is 166 bytes) with a
   buffer that ends exactly at its last byte, any contents; longer elements as one range up to 511, the largest TLV. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
extern volatile int lldpAny;
static uint8_t store[511];
void decode(void)
{
   const LldpMgmtAddrTlv1 *one; const LldpMgmtAddrTlv2 *two; const uint8_t *value; size_t n = (size_t) Frama_C_interval(0, 511);
   Frama_C_make_unknown((char *) store, sizeof(store));
   if(n <= 170) { /*@ split n; */ value = n ? store + (sizeof(store) - n) : NULL; }
   else value = store;
   lldpDecodeMgmtAddrTlv(value, n, lldpAny ? &one : NULL, lldpAny ? &two : NULL);
}
