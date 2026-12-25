#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint32_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.statsRemTablesDeletes = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetStatsRemTablesDeletes(&context, &output);
 lldpMgmtGetStatsRemTablesDeletes(&context, &context.statsRemTablesDeletes);
 lldpMgmtGetStatsRemTablesDeletes(&context, &context.numPorts);
#endif
 lldpMgmtGetStatsRemTablesDeletes(&context, NULL);
 lldpMgmtGetStatsRemTablesDeletes(NULL, &output);
 lldpMgmtGetStatsRemTablesDeletes(NULL, NULL);
 lldpMgmtGetStatsRemTablesDeletes(&context+1, NULL);
 lldpMgmtGetStatsRemTablesDeletes(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
