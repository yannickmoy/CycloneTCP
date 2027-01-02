/* Eva entry for the 802.1 setters: 0..3 ports, any index, any packets and lengths,
   any field values; VLAN names up to 39 characters; protocol ids up to 300 bytes. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_ext_dot1.h"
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
static char_t name[40];
static uint8_t proto[300];
void lldpDot1Entry(void)
{
   LldpAgentContext agentObject;
   LldpPortEntry tableObject[3];
   uint_t index = (agentPtr = &agentObject, tablePtr = tableObject, setup());
   size_t n = (size_t) lldpAny;
   LldpAgentContext *c = lldpAny ? &agent : NULL;
   fill(name, sizeof(name) - 1);
   name[39] = 0;
   fill(proto, sizeof(proto));
   if(n > sizeof(proto)) return;
   /* one Eva state per port count and per valid index; larger indexes stay a range */
   //@ split agent.numPorts;
   if(index <= 3)
   {
      //@ split index;
      ;
   }
   switch(lldpAny)
   {
   case 0: lldpDot1SetLocalPortVlanId(c, index, (uint16_t) lldpAny); break;
   case 1: lldpDot1SetLocalPortProtoVlanId(c, index, (uint8_t) lldpAny, (uint16_t) lldpAny); break;
   case 2: lldpDot1SetLocalVlanName(c, index, (uint16_t) lldpAny, lldpAny ? name : NULL); break;
   case 3: lldpDot1SetLocalProtocolId(c, index, lldpAny ? proto : NULL, n); break;
   default: lldpDot1DeleteLocalTlv(c, (LldpDot1Subtype) lldpAny);
   }
}
