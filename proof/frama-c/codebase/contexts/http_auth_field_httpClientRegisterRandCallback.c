#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if HTTP_CLIENT_AUTH_SUPPORT != ENABLED || HTTP_CLIENT_DIGEST_AUTH_SUPPORT != ENABLED
#error Check enabled authentication field setters
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed uint domain");
extern error_t proofCallbackA(uint8_t *,size_t);
extern error_t proofCallbackB(uint8_t *,size_t);
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 HttpClientRandCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.statusCode=marker;
 error_t result=httpClientRegisterRandCallback(NULL,callback);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=httpClientRegisterRandCallback(&context,NULL);
 /*@ assert null_callback: result==NO_ERROR && context.randCallback==\null; */
 /*@ assert initialized: \initialized(&context.randCallback); */
 result=httpClientRegisterRandCallback(&context,callback);
 /*@ assert stored: result==NO_ERROR && context.randCallback==callback; */
 result=httpClientRegisterRandCallback(&context,proofCallbackB);
 /*@ assert replaced: result==NO_ERROR && context.randCallback==proofCallbackB; */
 /*@ assert marker: context.statusCode==marker; */
 /*@ assert unrelated_modes: !\initialized(&context.authParams.allowedModes); */
 /*@ assert unrelated_username: !\initialized(&context.authParams.username[0]); */
 /*@ assert unrelated_buffer: !\initialized(&context.buffer[0]); */
 /*@ assert unrelated_network: !\initialized(&context.netContext); */
}
