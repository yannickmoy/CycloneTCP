#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint32_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.statsRemTablesAgeouts = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetStatsRemTablesAgeouts(&context, &output);
 lldpMgmtGetStatsRemTablesAgeouts(&context, &context.statsRemTablesAgeouts);
 lldpMgmtGetStatsRemTablesAgeouts(&context, &context.numPorts);
#endif
 lldpMgmtGetStatsRemTablesAgeouts(&context, NULL);
 lldpMgmtGetStatsRemTablesAgeouts(NULL, &output);
 lldpMgmtGetStatsRemTablesAgeouts(NULL, NULL);
 lldpMgmtGetStatsRemTablesAgeouts(&context+1, NULL);
 lldpMgmtGetStatsRemTablesAgeouts(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
