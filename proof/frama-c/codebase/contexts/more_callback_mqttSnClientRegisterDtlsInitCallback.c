#include "mqtt_sn/mqtt_sn_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout domain");
extern error_t proofCallbackA(MqttSnClientContext *,TlsContext *);
extern error_t proofCallbackB(MqttSnClientContext *,TlsContext *);
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext obj;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);obj.timeout=marker;
 MqttSnClientDtlsInitCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 error_t e=mqttSnClientRegisterDtlsInitCallback(NULL,NULL);
 /*@ assert both_null: e==ERROR_INVALID_PARAMETER; */
 e=mqttSnClientRegisterDtlsInitCallback(NULL,callback);
 /*@ assert null_object: e==ERROR_INVALID_PARAMETER; */
 e=mqttSnClientRegisterDtlsInitCallback(&obj,NULL);
 /*@ assert null_callback: e==ERROR_INVALID_PARAMETER; */
 /*@ assert destination_unwritten: !\initialized(&obj.dtlsInitCallback); */
 e=mqttSnClientRegisterDtlsInitCallback(&obj+1,NULL);
 /*@ assert one_past_null_callback: e==ERROR_INVALID_PARAMETER; */
 e=mqttSnClientRegisterDtlsInitCallback(&obj,callback);
 /*@ assert exact_store: e==NO_ERROR && obj.dtlsInitCallback==callback; */
 /*@ assert destination_initialized: \initialized(&obj.dtlsInitCallback); */
 e=mqttSnClientRegisterDtlsInitCallback(&obj,proofCallbackB);
 /*@ assert replacement: e==NO_ERROR && obj.dtlsInitCallback==proofCallbackB; */
 e=mqttSnClientRegisterDtlsInitCallback(&obj,NULL);
 /*@ assert rejected_preserves: e==ERROR_INVALID_PARAMETER && obj.dtlsInitCallback==proofCallbackB; */
 /*@ assert timeout_preserved: obj.timeout==marker; */
 /*@ assert socket_unwritten: !\initialized(&obj.socket); */
}
