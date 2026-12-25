#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 uint32_t output;
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
 context.statsRemTablesLastChangeTime = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 lldpMgmtGetStatsRemTablesLastChangeTime(&context, &output);
 lldpMgmtGetStatsRemTablesLastChangeTime(&context, &context.statsRemTablesLastChangeTime);
 lldpMgmtGetStatsRemTablesLastChangeTime(&context, &context.numPorts);
#endif
 lldpMgmtGetStatsRemTablesLastChangeTime(&context, NULL);
 lldpMgmtGetStatsRemTablesLastChangeTime(NULL, &output);
 lldpMgmtGetStatsRemTablesLastChangeTime(NULL, NULL);
 lldpMgmtGetStatsRemTablesLastChangeTime(&context+1, NULL);
 lldpMgmtGetStatsRemTablesLastChangeTime(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.lldpdu.data[0]); */
 /*@ assert untouched_socket: !\initialized(&context.socket); */
}
