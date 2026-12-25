#include "mibs/lldp_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(_OS_PORT_NONE_H) || LLDP_SUPPORT != ENABLED || LLDP_MIB_SUPPORT != ENABLED
#error This proof is specific to the no-RTOS backend
#endif
_Static_assert(sizeof(OsMutex)==4 && sizeof(uint_t)==4,"Reviewed scalar mutex stub");
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 lldpMibBase.lldpAgentContext=&context;
 lldpMibUnlock();
 /*@ assert pointer_preserved: lldpMibBase.lldpAgentContext==&context; */
 /*@ assert mutex_unread: !\initialized(&context.mutex); */
 /*@ assert interval_unread: !\initialized(&context.msgTxInterval); */
 uint_t value=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.msgTxInterval=value;
 context.mutex=(OsMutex)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 OsMutex mutex=context.mutex;
 lldpMibBase.lldpAgentContext=&context;
 lldpMibUnlock();
 /*@ assert pointer_preserved: lldpMibBase.lldpAgentContext==&context; */
 /*@ assert interval_preserved: context.msgTxInterval==value; */
 /*@ assert mutex_preserved: context.mutex==mutex; */
 /*@ assert unrelated_unread: !\initialized(&context.numPorts); */
 static const LldpAgentContext readonlyContext={0};
 lldpMibBase.lldpAgentContext=(LldpAgentContext *)&readonlyContext;
 lldpMibUnlock();
 /*@ assert readonly_pointer_preserved: lldpMibBase.lldpAgentContext==&readonlyContext; */
 /*@ assert readonly_unchanged: readonlyContext.mutex==0 && readonlyContext.msgTxInterval==0; */
 const LldpAgentContext readonlyUnwritten;
 lldpMibBase.lldpAgentContext=(LldpAgentContext *)&readonlyUnwritten;
 lldpMibUnlock();
 /*@ assert readonly_unwritten: !\initialized(&readonlyUnwritten.mutex); */
 /*@ assert readonly_unwritten_pointer: lldpMibBase.lldpAgentContext==&readonlyUnwritten; */
}
