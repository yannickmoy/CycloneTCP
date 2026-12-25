#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpPortEntry ports[3];
 context.numPorts = 0;
 lldpSomethingChangedLocal(&context);
 /*@ assert untouched_empty_pointer: !\initialized(&context.ports); */
 context.ports = NULL;
 lldpSomethingChangedLocal(&context);
 context.ports = ports+3;
 lldpSomethingChangedLocal(&context);
 context.ports = ports;
 context.numPorts = 3;
 lldpSomethingChangedLocal(&context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
 /*@ assert all_marked: \forall integer k; 0 <= k < 3 ==> ports[k].somethingChangedLocal == TRUE; */
 /*@ assert all_initialized: \forall integer k; 0 <= k < 3 ==> \initialized(&ports[k].somethingChangedLocal); */
 /*@ assert untouched_payload: !\initialized(&ports[0].txInfo.data[0]); */
 ports[0].somethingChangedLocal = Frama_C_interval(INT_MIN, INT_MAX);
 ports[1].somethingChangedLocal = Frama_C_interval(INT_MIN, INT_MAX);
 ports[2].somethingChangedLocal = Frama_C_interval(INT_MIN, INT_MAX);
 lldpSomethingChangedLocal(&context);
 /*@ assert all_remarked: \forall integer k; 0 <= k < 3 ==> ports[k].somethingChangedLocal == TRUE; */
#endif
 /*@ assert stable_count: context.numPorts == 3; */
 /*@ assert stable_table: context.ports == ports; */
 /*@ assert untouched_port_context: !\initialized(&ports[0].context); */
 /*@ assert untouched_context: !\initialized(&context.numNeighbors); */
}
