#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint32_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.statsRemTablesDrops = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetStatsRemTablesDrops(&context, &output);
 lldpMgmtGetStatsRemTablesDrops(&context, &context.statsRemTablesDrops);
 lldpMgmtGetStatsRemTablesDrops(&context, &context.numPorts);
#endif
 lldpMgmtGetStatsRemTablesDrops(&context, NULL);
 lldpMgmtGetStatsRemTablesDrops(NULL, &output);
 lldpMgmtGetStatsRemTablesDrops(NULL, NULL);
 lldpMgmtGetStatsRemTablesDrops(&context+1, NULL);
 lldpMgmtGetStatsRemTablesDrops(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
