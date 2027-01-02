/* Eva entry for the looping TLV functions: any packet contents, any length up to
   the capacity, any type/index/OUI, TLV payloads of 0..511 bytes.
   Bound: all 500 buffer bytes are initialized, also those past the length. */
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_tlv.h"
extern volatile int lldpAny;
static LldpDataUnit unit;
static uint8_t payload[511];
void lldpLoopsEntry(void)
{
   uint_t i;
   const uint8_t *value;
   size_t n, length = (size_t) lldpAny;
   for(i = 0; i < sizeof(unit.data); i++) unit.data[i] = (uint8_t) lldpAny;
   for(i = 0; i < sizeof(payload); i++) payload[i] = (uint8_t) lldpAny;
   if(length > sizeof(unit.data)) return;
   unit.length = length;             /* cursor deliberately uninitialized */
   n = (size_t) lldpAny;
   if(n > sizeof(payload)) return;
   switch(lldpAny)
   {
   case 0: lldpGetTlv(&unit, (uint8_t) lldpAny, (uint_t) lldpAny, &value, &n); break;
   case 1: lldpGetOrgDefTlv(&unit, (uint32_t) lldpAny, (uint8_t) lldpAny, (uint_t) lldpAny, &value, &n); break;
   case 2: lldpDeleteTlv(&unit, (uint8_t) lldpAny, (uint_t) lldpAny); break;
   case 3: lldpDeleteOrgDefTlv(&unit, (uint32_t) lldpAny, (uint8_t) lldpAny, (uint_t) lldpAny); break;
   case 4: lldpSetTlv(&unit, (uint8_t) lldpAny, (uint_t) lldpAny, payload, n, lldpAny); break;
   default: lldpSetOrgDefTlv(&unit, (uint32_t) lldpAny, (uint8_t) lldpAny, (uint_t) lldpAny, payload, n, lldpAny);
   }
}
