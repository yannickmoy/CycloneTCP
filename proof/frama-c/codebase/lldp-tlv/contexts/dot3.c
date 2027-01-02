/* Eva entry for the 802.3 setters: 0..3 ports, any index, any packet contents and
   lengths, any field values, optional extensions present or absent. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_ext_dot3.h"
extern volatile int lldpAny;
static LldpAgentContext *agentPtr;   /* point to uninitialized automatic objects */
static LldpPortEntry *tablePtr;
#define agent (*agentPtr)
#define table tablePtr
static LldpDot3DllClassExt dll;
static LldpDot3Type34Ext type34;
static uint8_t meas[20];
/* every byte initialized with an arbitrary value */
#define fill(p, n) Frama_C_make_unknown((char *) (p), (n))
void lldpDot3Entry(void)
{
   LldpAgentContext agentObject;
   LldpPortEntry tableObject[3];
   uint_t i;
   LldpAgentContext *c = (agentPtr = &agentObject, tablePtr = tableObject, lldpAny ? &agent : NULL);
   uint_t ports = (uint_t) lldpAny, index = (uint_t) lldpAny;
   if(ports > 3) return;
   fill(&dll, sizeof(dll)); fill(&type34, sizeof(type34)); fill(meas, sizeof(meas));
   agent.numPorts = ports;
   agent.ports = table;
   for(i = 0; i < 3; i++)
   {
      size_t n = (size_t) lldpAny;
      if(n > sizeof(table[i].txInfo.data)) return;
      fill(table[i].txInfo.data, sizeof(table[i].txInfo.data));
      table[i].txInfo.length = n;
   }
   /* one Eva state per port count and per valid index; larger indexes stay a range */
   //@ split agent.numPorts;
   if(index <= 3)
   {
      //@ split index;
      ;
   }
   switch(lldpAny)
   {
   case 0: lldpDot3SetLocalMacPhyConfigStatus(c, index, (uint8_t) lldpAny, (uint16_t) lldpAny, (uint16_t) lldpAny); break;
   case 1: lldpDot3SetLocalPowerViaMdi(c, index, (uint8_t) lldpAny, (LldpDot3PsePowerPair) lldpAny, (LldpDot3PowerClass) lldpAny,
              lldpAny ? &dll : NULL, lldpAny ? &type34 : NULL); break;
   case 2: lldpDot3SetLocalLinkAggregation(c, index, (uint8_t) lldpAny, (uint32_t) lldpAny); break;
   case 3: lldpDot3SetLocalMaxFrameSize(c, index, (uint16_t) lldpAny); break;
   case 4: lldpDot3SetLocalPowerViaMdiMeas(c, index, meas, (uint16_t) lldpAny); break;
   default: lldpDot3DeleteLocalTlv(c, (LldpDot3Subtype) lldpAny);
   }
}
