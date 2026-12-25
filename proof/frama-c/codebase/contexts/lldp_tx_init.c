#include "lldp/lldp_procedures.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check enabled LLDP transmit initialization
#endif
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;LldpPortEntry port;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 uint8_t index=Frama_C_interval(0,255);box.port.portIndex=index;
 /*@ assert flag_unwritten: !\initialized(&box.port.somethingChangedLocal); */
 lldpTxInitializeLLDP(&box.port);
 /*@ assert cleared: box.port.somethingChangedLocal==FALSE; */
 /*@ assert initialized: \initialized(&box.port.somethingChangedLocal); */
 box.port.somethingChangedLocal=Frama_C_interval(INT_MIN,INT_MAX);
 lldpTxInitializeLLDP(&box.port);
 /*@ assert arbitrary_cleared: box.port.somethingChangedLocal==FALSE; */
 lldpTxInitializeLLDP(&box.port);
 /*@ assert repeated_clear: box.port.somethingChangedLocal==FALSE; */
 /*@ assert index_preserved: box.port.portIndex==index; */
 /*@ assert context_unwritten: !\initialized(&box.port.context); */
 /*@ assert state_unwritten: !\initialized(&box.port.txState); */
 /*@ assert enabled_unwritten: !\initialized(&box.port.portEnabled); */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
