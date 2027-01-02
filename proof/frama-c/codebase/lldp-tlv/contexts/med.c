/* Eva entry for the LLDP-MED setters: 0..3 ports, any index, any packets and
   lengths, any field values; strings up to 39 characters; locations up to 300 bytes. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_ext_med.h"
extern volatile int lldpAny;
static LldpAgentContext *agentPtr;   /* point to uninitialized automatic objects */
static LldpPortEntry *tablePtr;
#define agent (*agentPtr)
#define table tablePtr
/* every byte initialized with an arbitrary value */
#define fill(p, n) Frama_C_make_unknown((char *) (p), (n))
static void unit(LldpDataUnit *u)
{
   size_t n = (size_t) lldpAny;
   fill(u->data, sizeof(u->data));
   if(n > sizeof(u->data)) n = 0;
   u->length = n;
}
static uint_t setup(void)
{
   uint_t i, index = (uint_t) lldpAny, ports = (uint_t) lldpAny;
   agent.numPorts = ports <= 3 ? ports : 0;
   agent.ports = table;
   unit(&agent.txInfo);
   for(i = 0; i < 3; i++) unit(&table[i].txInfo);
   return index;
}
static char_t text[40];
static uint8_t place[300];
void lldpMedEntry(void)
{
   LldpAgentContext agentObject;
   LldpPortEntry tableObject[3];
   uint_t index = (agentPtr = &agentObject, tablePtr = tableObject, setup());
   size_t n = (size_t) lldpAny;
   LldpAgentContext *c = lldpAny ? &agent : NULL;
   const char_t *s = lldpAny ? text : NULL;
   fill(text, sizeof(text) - 1);
   text[39] = 0;
   fill(place, sizeof(place));
   if(n > sizeof(place)) return;
   /* one Eva state per port count and per valid index; larger indexes stay a range */
   //@ split agent.numPorts;
   if(index <= 3)
   {
      //@ split index;
      ;
   }
   switch(lldpAny)
   {
   case 0: lldpMedSetLocalCap(c, (uint16_t) lldpAny, (LldpMedDeviceType) lldpAny); break;
   case 1: lldpMedSetLocalNetworkPolicy(c, index, (LldpMedAppType) lldpAny, lldpAny, lldpAny, (uint16_t) lldpAny, (uint8_t) lldpAny, (uint8_t) lldpAny); break;
   case 2: lldpMedSetLocalLocationId(c, index, (LldpMedLocationDataFormat) lldpAny, lldpAny ? place : NULL, n); break;
   case 3: lldpMedSetLocalExtPowerViaMdi(c, index, (LldpMedPowerType) lldpAny, (LldpMedPowerSource) lldpAny, (LldpMedPowerPriority) lldpAny, (uint16_t) lldpAny); break;
   case 4: lldpMedSetLocalHardwareRevision(c, s); break;
   case 5: lldpMedSetLocalFirmwareRevision(c, s); break;
   case 6: lldpMedSetLocalSoftwareRevision(c, s); break;
   case 7: lldpMedSetLocalSerialNumber(c, s); break;
   case 8: lldpMedSetLocalManufacturerName(c, s); break;
   case 9: lldpMedSetLocalModelName(c, s); break;
   case 10: lldpMedSetLocalAssetId(c, s); break;
   default: lldpMedDeleteLocalTlv(c, (LldpMedSubtype) lldpAny);
   }
}
