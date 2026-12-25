#include "nts/nts_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NTS_CLIENT_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(bool_t)==4 && (bool_t)-1<0 && AEAD_AES_SIV_CMAC_256==15,"Reviewed parser profile and identifier");
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;uint8_t body[2];error_t e;
 context.aeadAlgoNegoRecordReceived=Frama_C_interval(INT32_MIN,-1);bool_t negative=context.aeadAlgoNegoRecordReceived;
 e=ntsClientParseAeadAlgoNegoRecord(&context,NULL,2);
 /*@ assert negative_duplicate: e==ERROR_INVALID_SYNTAX && context.aeadAlgoNegoRecordReceived==negative; */
 /*@ assert duplicate_unused_body: !\initialized(&body[0]); */
 context.aeadAlgoNegoRecordReceived=Frama_C_interval(1,INT32_MAX);bool_t positive=context.aeadAlgoNegoRecordReceived;
 e=ntsClientParseAeadAlgoNegoRecord(&context,body+2,SIZE_MAX);
 /*@ assert positive_duplicate: e==ERROR_INVALID_SYNTAX && context.aeadAlgoNegoRecordReceived==positive; */
 context.aeadAlgoNegoRecordReceived=0;size_t short_length=Frama_C_unsigned_long_long_interval(0,1);
 e=ntsClientParseAeadAlgoNegoRecord(&context,NULL,short_length);
 /*@ assert short_error: e==ERROR_UNSUPPORTED_ALGO && context.aeadAlgoNegoRecordReceived==TRUE; */
 context.aeadAlgoNegoRecordReceived=0;size_t long_length=Frama_C_unsigned_long_long_interval(3,SIZE_MAX);
 e=ntsClientParseAeadAlgoNegoRecord(&context,body+2,long_length);
 /*@ assert long_error: e==ERROR_UNSUPPORTED_ALGO && context.aeadAlgoNegoRecordReceived==TRUE; */
 e=ntsClientParseAeadAlgoNegoRecord(&context,NULL,2);
 /*@ assert error_consumed_record: e==ERROR_INVALID_SYNTAX && context.aeadAlgoNegoRecordReceived==TRUE; */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);body[0]=high;body[1]=low;context.aeadAlgoNegoRecordReceived=0;
 context.timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);systime_t marker=context.timeout;
 e=ntsClientParseAeadAlgoNegoRecord(&context,body,2);
 /*@ assert arbitrary_result: e==((high==MSB(AEAD_AES_SIV_CMAC_256) && low==LSB(AEAD_AES_SIV_CMAC_256))?NO_ERROR:ERROR_UNSUPPORTED_ALGO); */
 /*@ assert consumed: context.aeadAlgoNegoRecordReceived==TRUE && \initialized(&context.aeadAlgoNegoRecordReceived); */
 /*@ assert body_frame: body[0]==high && body[1]==low; */
 /*@ assert unrelated_frame: context.timeout==marker; */
 static const uint8_t expected[2]={MSB(AEAD_AES_SIV_CMAC_256),LSB(AEAD_AES_SIV_CMAC_256)};context.aeadAlgoNegoRecordReceived=0;
 e=ntsClientParseAeadAlgoNegoRecord(&context,expected,2);
 /*@ assert accepted: e==NO_ERROR && context.aeadAlgoNegoRecordReceived==TRUE; */
 e=ntsClientParseAeadAlgoNegoRecord(&context,NULL,2);
 /*@ assert repeated: e==ERROR_INVALID_SYNTAX && context.aeadAlgoNegoRecordReceived==TRUE; */
 context.aeadAlgoNegoRecordReceived=0;body[0]=MSB(AEAD_AES_SIV_CMAC_256)^1;body[1]=LSB(AEAD_AES_SIV_CMAC_256);
 e=ntsClientParseAeadAlgoNegoRecord(&context,body,2);
 /*@ assert wrong_high: e==ERROR_UNSUPPORTED_ALGO && context.aeadAlgoNegoRecordReceived==TRUE; */
 context.aeadAlgoNegoRecordReceived=0;body[0]=MSB(AEAD_AES_SIV_CMAC_256);body[1]=LSB(AEAD_AES_SIV_CMAC_256)^1;
 e=ntsClientParseAeadAlgoNegoRecord(&context,body,2);
 /*@ assert wrong_low: e==ERROR_UNSUPPORTED_ALGO && context.aeadAlgoNegoRecordReceived==TRUE; */
 context.aeadAlgoNegoRecordReceived=0;uint8_t *alias=(uint8_t *)&context.aeadAlgoNegoRecordReceived;
 e=ntsClientParseAeadAlgoNegoRecord(&context,alias,2);
 /*@ assert alias_result: e==((alias[0]==MSB(AEAD_AES_SIV_CMAC_256) && alias[1]==LSB(AEAD_AES_SIV_CMAC_256))?NO_ERROR:ERROR_UNSUPPORTED_ALGO); */
 /*@ assert alias_consumed: context.aeadAlgoNegoRecordReceived==TRUE; */
 context.aeadAlgoNegoRecordReceived=0;
 e=ntsClientParseAeadAlgoNegoRecord(&context,alias+1,2);
 /*@ assert shifted_alias: e==((alias[1]==MSB(AEAD_AES_SIV_CMAC_256) && alias[2]==LSB(AEAD_AES_SIV_CMAC_256))?NO_ERROR:ERROR_UNSUPPORTED_ALGO); */
 /*@ assert alias_frame: context.timeout==marker; */
}
