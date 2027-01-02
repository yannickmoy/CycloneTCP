/* Eva entry for the trace functions: any packet, any TLV inside it, any name list lookup. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_debug.h"
static LldpDataUnit unit; static uint8_t exact[511]; static LldpTlv item; extern volatile int lldpAny;
static const LldpParamName names[3] = {{1, "one"}, {2, NULL}, {1, "other"}};
void debugA(void)
{
   Frama_C_make_unknown((char *) &unit, sizeof(unit));
   if(unit.length > sizeof(unit.data)) unit.length = 0;
   if(lldpAny) { lldpDumpDataUnit(&unit); return; }
   if(lldpAny)
   {
      uint_t value = (uint_t) lldpAny; size_t count = (size_t) Frama_C_interval(0, 3);
      //@ split count;
      if(value < 4) { /*@ split value; */ lldpGetParamName(value, names, count); }
      else lldpGetParamName(value, names, count);
      return;
   }
}
/* every element length 0..511, any type and contents: a complete input domain for lldpDumpTlv by itself */
void dumpExact(void)
{
   /* each length 0..511 (the largest element) in a buffer that ends exactly at its last byte */
   Frama_C_make_unknown((char *) exact, sizeof(exact));
   {
      size_t n;
      //@ loop unroll 600;
      for(n = 0; n <= sizeof(exact); n++)
      {
         item.pos = 0; item.type = (uint8_t) lldpAny; item.length = n;
         item.value = n ? exact + (sizeof(exact) - n) : NULL;
         lldpDumpTlv(&item);
      }
   }
}
#include "lldp/lldp_tlv.c"
#ifdef LLDP_VERBOSE_MODEL
void osSuspendAllTasks(void) {}
void osResumeAllTasks(void) {}
#undef TRACE_LEVEL
#include "../Common/debug.c"
#endif
