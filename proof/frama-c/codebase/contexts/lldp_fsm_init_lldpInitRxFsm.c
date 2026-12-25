#include "lldp/lldp_rx_fsm.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG
#error These callers exclude debug-output effects
#endif
_Static_assert(sizeof(LldpRxState)==4 && (LldpRxState)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed state and enable widths");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;LldpPortEntry port;uint32_t right;} box;
 LldpAgentContext context;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 LldpRxState oldState=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.port.rxState=oldState;box.port.portEnabled=0;box.port.context=NULL;
 lldpInitRxFsm(&box.port);
 /*@ assert inactive_initial: box.port.rxState==LLDP_STATE_LLDP_WAIT_PORT_OPERATIONAL; */
 /*@ assert inactive_context: box.port.context==\null && box.port.portEnabled==0; */
 box.port.context=&context+1;box.port.rxState=oldState;
 lldpInitRxFsm(&box.port);
 /*@ assert opaque_context: box.port.context==&context+1 && box.port.rxState==LLDP_STATE_LLDP_WAIT_PORT_OPERATIONAL; */
 /*@ assert busy_unwritten: !\initialized(&context.busy); */
 bool_t enable=Frama_C_interval(INT_MIN,INT_MAX);if(enable==0)enable=-1;
 box.port.portEnabled=enable;box.port.context=&context;box.port.rxState=oldState;
 lldpInitRxFsm(&box.port);
 /*@ assert active_initial: box.port.rxState==LLDP_STATE_LLDP_WAIT_PORT_OPERATIONAL; */
 /*@ assert active_busy: context.busy==TRUE && \initialized(&context.busy); */
 /*@ assert enabled_preserved: box.port.portEnabled==enable; */
 /*@ assert pointer_preserved: box.port.context==&context; */
 lldpInitRxFsm(&box.port);
 /*@ assert repeated_initial: box.port.rxState==LLDP_STATE_LLDP_WAIT_PORT_OPERATIONAL && context.busy==TRUE; */
 /*@ assert index_unwritten: !\initialized(&box.port.portIndex); */
 /*@ assert num_ports_unwritten: !\initialized(&context.numPorts); */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
