/* Eva entry for the procedures: real TLV code and neighbor helpers, one port, 0..2 neighbors, any packet
   contents and lengths; all tables initialized, as lldpInit leaves them. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_procedures.h"
extern volatile int lldpAny;
extern void lldpSendCallbackModel(LldpPortEntry *port, LldpDataUnit *lldpdu);
static LldpAgentContext agent; static LldpPortEntry thePort; static LldpNeighborEntry near[2];
#define ANY(x) Frama_C_make_unknown((char *) &(x), sizeof(x))
static void setup(void)
{
   uint_t k;
   ANY(agent); ANY(thePort); ANY(near);
   thePort.context = &agent; agent.ports = &thePort; agent.numPorts = 1;
   agent.neighbors = near; agent.numNeighbors = (uint_t) Frama_C_interval(0, 2);
   agent.sendCallback = lldpAny ? NULL : lldpSendCallbackModel; agent.socket = NULL;
   if(agent.txInfo.length > sizeof(agent.txInfo.data)) agent.txInfo.length = 0;
   if(agent.lldpdu.length > sizeof(agent.lldpdu.data)) agent.lldpdu.length = 0;
   if(thePort.txInfo.length > sizeof(thePort.txInfo.data)) thePort.txInfo.length = 0;
   for(k = 0; k < 2; k++) if(near[k].rxInfo.length > sizeof(near[k].rxInfo.data)) near[k].rxInfo.length = 0;
}
void procA(void) { setup(); if(lldpAny) lldpMibConstrInfoLldpdu(&thePort); else lldpMibConstrShutdownLldpdu(&thePort); }
void procB(void) { setup(); if(lldpAny) lldpMibDeleteObjects(&thePort); else lldpRxInitializeLLDP(&thePort); }
void procC(void) { setup(); if(lldpAny) lldpTxFrame(&thePort); else if(lldpAny) lldpTxInitializeLLDP(&thePort); else lldpMibUpdateObjects(&thePort); }
void procD(void) { setup(); lldpRxProcessFrame(&thePort); }
#include "lldp/lldp_tlv.c"
#include "lldp/lldp_misc.c"
#include "lldp/lldp_debug.c"
