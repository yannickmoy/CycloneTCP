/* Negative control: actual existing helper with a 33-port table. */
#include "igmp/igmp_snooping_misc.c"
void proofEvaGeneratedEntry(void) {
 IgmpSnoopingPort ports[33] = {0};
 IgmpSnoopingContext context;
 context.numPorts = 33;
 context.ports = ports;
 ports[32].routerPresent = TRUE;
 (void) igmpSnoopingGetRouterPorts(&context);
}
#ifdef PROOF_NATIVE_NEGATIVE_CONTROL
int main(void) { proofEvaGeneratedEntry(); return 0; }
#endif
