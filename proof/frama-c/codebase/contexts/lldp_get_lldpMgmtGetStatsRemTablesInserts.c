#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint32_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.statsRemTablesInserts = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetStatsRemTablesInserts(&context, &output);
 lldpMgmtGetStatsRemTablesInserts(&context, &context.statsRemTablesInserts);
 lldpMgmtGetStatsRemTablesInserts(&context, &context.numPorts);
#endif
 lldpMgmtGetStatsRemTablesInserts(&context, NULL);
 lldpMgmtGetStatsRemTablesInserts(NULL, &output);
 lldpMgmtGetStatsRemTablesInserts(NULL, NULL);
 lldpMgmtGetStatsRemTablesInserts(&context+1, NULL);
 lldpMgmtGetStatsRemTablesInserts(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
