#include "lldp/lldp_tx_fsm.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG
#error These callers exclude debug-output effects
#endif
_Static_assert(sizeof(LldpTxState)==4 && (LldpTxState)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed state and enable widths");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;LldpPortEntry port;uint32_t right;} box;
 LldpAgentContext context;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 LldpTxState oldState=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.port.txState=oldState;box.port.portEnabled=0;box.port.context=NULL;
 /*@ assert flag_unwritten: !\initialized(&box.port.somethingChangedLocal); */
 lldpInitTxFsm(&box.port);
 /*@ assert inactive_initial: box.port.txState==LLDP_STATE_TX_LLDP_INITIALIZE; */
 /*@ assert inactive_context: box.port.context==\null && box.port.portEnabled==0; */
 /*@ assert inactive_clear: box.port.somethingChangedLocal==FALSE && \initialized(&box.port.somethingChangedLocal); */
 box.port.context=&context+1;box.port.txState=oldState;
 lldpInitTxFsm(&box.port);
 /*@ assert opaque_context: box.port.context==&context+1 && box.port.txState==LLDP_STATE_TX_LLDP_INITIALIZE; */
 /*@ assert busy_unwritten: !\initialized(&context.busy); */
 bool_t enable=Frama_C_interval(INT_MIN,INT_MAX);if(enable==0)enable=-1;
 box.port.portEnabled=enable;box.port.context=&context;box.port.txState=oldState;
 lldpInitTxFsm(&box.port);
 /*@ assert active_initial: box.port.txState==LLDP_STATE_TX_LLDP_INITIALIZE; */
 /*@ assert active_busy: context.busy==TRUE && \initialized(&context.busy); */
 /*@ assert enabled_preserved: box.port.portEnabled==enable; */
 /*@ assert pointer_preserved: box.port.context==&context; */
 box.port.somethingChangedLocal=Frama_C_interval(INT_MIN,INT_MAX);
 lldpInitTxFsm(&box.port);
 /*@ assert repeated_initial: box.port.txState==LLDP_STATE_TX_LLDP_INITIALIZE && context.busy==TRUE; */
 /*@ assert repeated_clear: box.port.somethingChangedLocal==FALSE; */
 /*@ assert index_unwritten: !\initialized(&box.port.portIndex); */
 /*@ assert num_ports_unwritten: !\initialized(&context.numPorts); */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
