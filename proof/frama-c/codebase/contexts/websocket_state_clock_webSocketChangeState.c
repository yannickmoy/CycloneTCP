#include "proof/frama-c/models/snmp_boot_clock.h"
#include "web_socket/web_socket_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires pinned no-RTOS clock
#endif
_Static_assert(sizeof(WebSocketState)==4 && (WebSocketState)-1>0 && sizeof(systime_t)==4,"Reviewed uint32 state/time");
void proofEvaGeneratedEntry(void) {
 WebSocket socket;
 WebSocketState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 webSocketChangeState(&socket,state);
 /*@ assert state_exact: socket.state==state; */
 /*@ assert state_initialized: \initialized(&socket.state); */
 /*@ assert timestamp_initialized: \initialized(&socket.timestamp); */
 /*@ assert tx_initial: socket.txContext.state==WS_SUB_STATE_INIT; */
 /*@ assert rx_initial: socket.rxContext.state==WS_SUB_STATE_INIT; */
 /*@ assert substates_initialized: \initialized(&socket.txContext.state) && \initialized(&socket.rxContext.state); */
 /*@ assert timeout_unwritten: !\initialized(&socket.timeout); */
 /*@ assert tx_buffer_unwritten: !\initialized(&socket.txContext.bufferLen); */
 /*@ assert rx_buffer_unwritten: !\initialized(&socket.rxContext.bufferLen); */
 /*@ assert endpoint_unwritten: !\initialized(&socket.endpoint); */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 webSocketChangeState(&socket,state);
 /*@ assert repeat_state: socket.state==state; */
 /*@ assert repeat_substates: socket.txContext.state==WS_SUB_STATE_INIT && socket.rxContext.state==WS_SUB_STATE_INIT; */
 /*@ assert repeat_timestamp: \initialized(&socket.timestamp); */
}
