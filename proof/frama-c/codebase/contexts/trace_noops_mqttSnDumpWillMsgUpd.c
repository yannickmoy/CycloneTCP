#include "mqtt_sn/mqtt_sn_debug.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if MQTT_SN_TRACE_LEVEL>=5
#error Expected current low-trace profile
#endif
_Static_assert(TRACE_LEVEL_ERROR==2 && TRACE_LEVEL_DEBUG==5 && sizeof(size_t)==8,"Reviewed trace levels and size_t");
void proofEvaGeneratedEntry(void){
 size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 uint8_t bytes[16],fresh[1];uint8_t marker=(uint8_t)Frama_C_interval(0,255);bytes[0]=marker;
 error_t e=mqttSnDumpWillMsgUpd(bytes,length);
 /*@ assert success: e==NO_ERROR; */
 /*@ assert frame: bytes[0]==marker; */
 e=mqttSnDumpWillMsgUpd(fresh,length);
 /*@ assert fresh_untouched: e==NO_ERROR && !\initialized(fresh+0); */
 e=mqttSnDumpWillMsgUpd(NULL,SIZE_MAX);
 /*@ assert null_success: e==NO_ERROR; */
 e=mqttSnDumpWillMsgUpd(bytes+16,SIZE_MAX);
 /*@ assert one_past_success: e==NO_ERROR; */
 const uint8_t readonly[1];
 e=mqttSnDumpWillMsgUpd(readonly,length);
 /*@ assert readonly_preserved: e==NO_ERROR && !\initialized(readonly+0); */
}
