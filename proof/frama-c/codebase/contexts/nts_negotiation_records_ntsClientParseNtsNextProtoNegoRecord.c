#include "nts/nts_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NTS_CLIENT_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(bool_t)==4 && (bool_t)-1<0 && NTS_PROTOCOL_ID_NTPV4==0,"Reviewed parser profile and identifier");
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;uint8_t body[2];error_t e;
 context.ntsNextProtoNegoRecordReceived=Frama_C_interval(INT32_MIN,-1);bool_t negative=context.ntsNextProtoNegoRecordReceived;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,NULL,2);
 /*@ assert negative_duplicate: e==ERROR_INVALID_SYNTAX && context.ntsNextProtoNegoRecordReceived==negative; */
 /*@ assert duplicate_unused_body: !\initialized(&body[0]); */
 context.ntsNextProtoNegoRecordReceived=Frama_C_interval(1,INT32_MAX);bool_t positive=context.ntsNextProtoNegoRecordReceived;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,body+2,SIZE_MAX);
 /*@ assert positive_duplicate: e==ERROR_INVALID_SYNTAX && context.ntsNextProtoNegoRecordReceived==positive; */
 context.ntsNextProtoNegoRecordReceived=0;size_t short_length=Frama_C_unsigned_long_long_interval(0,1);
 e=ntsClientParseNtsNextProtoNegoRecord(&context,NULL,short_length);
 /*@ assert short_error: e==ERROR_INVALID_PROTOCOL && context.ntsNextProtoNegoRecordReceived==TRUE; */
 context.ntsNextProtoNegoRecordReceived=0;size_t long_length=Frama_C_unsigned_long_long_interval(3,SIZE_MAX);
 e=ntsClientParseNtsNextProtoNegoRecord(&context,body+2,long_length);
 /*@ assert long_error: e==ERROR_INVALID_PROTOCOL && context.ntsNextProtoNegoRecordReceived==TRUE; */
 e=ntsClientParseNtsNextProtoNegoRecord(&context,NULL,2);
 /*@ assert error_consumed_record: e==ERROR_INVALID_SYNTAX && context.ntsNextProtoNegoRecordReceived==TRUE; */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);body[0]=high;body[1]=low;context.ntsNextProtoNegoRecordReceived=0;
 context.timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);systime_t marker=context.timeout;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,body,2);
 /*@ assert arbitrary_result: e==((high==MSB(NTS_PROTOCOL_ID_NTPV4) && low==LSB(NTS_PROTOCOL_ID_NTPV4))?NO_ERROR:ERROR_INVALID_PROTOCOL); */
 /*@ assert consumed: context.ntsNextProtoNegoRecordReceived==TRUE && \initialized(&context.ntsNextProtoNegoRecordReceived); */
 /*@ assert body_frame: body[0]==high && body[1]==low; */
 /*@ assert unrelated_frame: context.timeout==marker; */
 static const uint8_t expected[2]={MSB(NTS_PROTOCOL_ID_NTPV4),LSB(NTS_PROTOCOL_ID_NTPV4)};context.ntsNextProtoNegoRecordReceived=0;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,expected,2);
 /*@ assert accepted: e==NO_ERROR && context.ntsNextProtoNegoRecordReceived==TRUE; */
 e=ntsClientParseNtsNextProtoNegoRecord(&context,NULL,2);
 /*@ assert repeated: e==ERROR_INVALID_SYNTAX && context.ntsNextProtoNegoRecordReceived==TRUE; */
 context.ntsNextProtoNegoRecordReceived=0;body[0]=MSB(NTS_PROTOCOL_ID_NTPV4)^1;body[1]=LSB(NTS_PROTOCOL_ID_NTPV4);
 e=ntsClientParseNtsNextProtoNegoRecord(&context,body,2);
 /*@ assert wrong_high: e==ERROR_INVALID_PROTOCOL && context.ntsNextProtoNegoRecordReceived==TRUE; */
 context.ntsNextProtoNegoRecordReceived=0;body[0]=MSB(NTS_PROTOCOL_ID_NTPV4);body[1]=LSB(NTS_PROTOCOL_ID_NTPV4)^1;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,body,2);
 /*@ assert wrong_low: e==ERROR_INVALID_PROTOCOL && context.ntsNextProtoNegoRecordReceived==TRUE; */
 context.ntsNextProtoNegoRecordReceived=0;uint8_t *alias=(uint8_t *)&context.ntsNextProtoNegoRecordReceived;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,alias,2);
 /*@ assert alias_result: e==((alias[0]==MSB(NTS_PROTOCOL_ID_NTPV4) && alias[1]==LSB(NTS_PROTOCOL_ID_NTPV4))?NO_ERROR:ERROR_INVALID_PROTOCOL); */
 /*@ assert alias_consumed: context.ntsNextProtoNegoRecordReceived==TRUE; */
 context.ntsNextProtoNegoRecordReceived=0;
 e=ntsClientParseNtsNextProtoNegoRecord(&context,alias+1,2);
 /*@ assert shifted_alias: e==((alias[1]==MSB(NTS_PROTOCOL_ID_NTPV4) && alias[2]==LSB(NTS_PROTOCOL_ID_NTPV4))?NO_ERROR:ERROR_INVALID_PROTOCOL); */
 /*@ assert alias_frame: context.timeout==marker; */
}
