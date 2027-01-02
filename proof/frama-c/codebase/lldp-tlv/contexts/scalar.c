/* Eva entry for the setters, scalar getters, statistics and the neighbor-table search: 0..3 ports, 0..3 neighbors,
   any index, value and commit flag, context possibly NULL; all tables initialized as lldpInit leaves them.
   outputs possibly NULL (the getters check them). */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_mgmt.h"
extern volatile int lldpAny;
static LldpAgentContext agent; static LldpPortEntry table[3]; static LldpNeighborEntry near[3];
#define ANY(x) Frama_C_make_unknown((char *) &(x), sizeof(x))
static LldpAgentContext *setup(void)
{
   ANY(agent); ANY(table); ANY(near);
   agent.numPorts = (uint_t) Frama_C_interval(0, 3); agent.ports = agent.numPorts ? table : NULL;
   agent.numNeighbors = (uint_t) Frama_C_interval(0, 3); agent.neighbors = agent.numNeighbors ? near : NULL;
   return lldpAny ? &agent : NULL;
}
#define P ((uint_t) lldpAny)
#define V ((uint_t) lldpAny)
#define C ((bool_t) lldpAny)
#define OPT(x) (lldpAny ? (x) : NULL)
void scalarA(void)
{
   LldpAgentContext *c = setup();
   //@ split agent.numPorts;
   switch(lldpAny)
   {
   case 0: lldpMgmtSetMsgTxInterval(c, V, C); break;
   case 1: lldpMgmtSetMsgTxHold(c, V, C); break;
   case 2: lldpMgmtSetReinitDelay(c, V, C); break;
   case 3: lldpMgmtSetTxDelay(c, V, C); break;
   case 4: lldpMgmtSetNotificationInterval(c, V, C); break;
   case 5: lldpMgmtSetAdminStatus(c, P, (LldpAdminStatus) lldpAny, C); break;
   case 6: lldpMgmtSetNotificationEnable(c, P, C, C); break;
   case 7: lldpMgmtSetBasicTlvFilter(c, P, (uint8_t) lldpAny, C); break;
   default: if(c) lldpMgmtFindRemoteTableEntry(c, V, P, V);
   }
}
void scalarB(void)
{
   LldpAgentContext *c = setup(); uint_t u; LldpAdminStatus s; bool_t b; uint8_t m; uint32_t n;
   //@ split agent.numPorts;
   switch(lldpAny)
   {
   case 0: lldpMgmtGetMsgTxInterval(c, OPT(&u)); break;
   case 1: lldpMgmtGetMsgTxHold(c, OPT(&u)); break;
   case 2: lldpMgmtGetReinitDelay(c, OPT(&u)); break;
   case 3: lldpMgmtGetTxDelay(c, OPT(&u)); break;
   case 4: lldpMgmtGetNotificationInterval(c, OPT(&u)); break;
   case 5: lldpMgmtGetAdminStatus(c, P, OPT(&s)); break;
   case 6: lldpMgmtGetNotificationEnable(c, P, OPT(&b)); break;
   case 7: lldpMgmtGetMibBasicTlvsTxEnable(c, P, OPT(&m)); break;
   case 8: lldpMgmtGetStatsFramesOutTotal(c, P, OPT(&n)); break;
   case 9: lldpMgmtGetStatsFramesDiscardedTotal(c, P, OPT(&n)); break;
   case 10: lldpMgmtGetStatsFramesInErrorsTotal(c, P, OPT(&n)); break;
   case 11: lldpMgmtGetStatsFramesInTotal(c, P, OPT(&n)); break;
   case 12: lldpMgmtGetStatsTLVsDiscardedTotal(c, P, OPT(&n)); break;
   case 13: lldpMgmtGetStatsTLVsUnrecognizedTotal(c, P, OPT(&n)); break;
   case 14: lldpMgmtGetStatsAgeoutsTotal(c, P, OPT(&n)); break;
   case 15: lldpMgmtGetStatsRemTablesLastChangeTime(c, OPT(&n)); break;
   case 16: lldpMgmtGetStatsRemTablesInserts(c, OPT(&n)); break;
   case 17: lldpMgmtGetStatsRemTablesDeletes(c, OPT(&n)); break;
   case 18: lldpMgmtGetStatsRemTablesDrops(c, OPT(&n)); break;
   default: lldpMgmtGetStatsRemTablesAgeouts(c, OPT(&n));
   }
}
#include "lldp/lldp_tlv.c"
#include "lldp/lldp_misc.c"
