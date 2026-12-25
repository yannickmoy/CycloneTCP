#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if HTTP_CLIENT_AUTH_SUPPORT != ENABLED || HTTP_CLIENT_DIGEST_AUTH_SUPPORT != ENABLED
#error Check enabled authentication field setters
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed uint domain");
_Static_assert(sizeof(HttpAuthMode)==4 && (HttpAuthMode)-1>0,"Reviewed enum domain");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 char_t first=Frama_C_interval(CHAR_MIN,CHAR_MAX);
 HttpAuthMode old=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t result=httpClientSetAllowedAuthModes(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=httpClientSetAllowedAuthModes(&context,0);
 /*@ assert zero_stored: result==NO_ERROR && context.authParams.allowedModes==0; */
 /*@ assert username_unread: !\initialized(&context.authParams.username[0]); */
 /*@ assert selection_unwritten: !\initialized(&context.authParams.selectedMode); */
 context.authParams.username[0]=0;
 result=httpClientSetAllowedAuthModes(&context,HTTP_AUTH_MODE_BASIC);
 /*@ assert basic_empty: result==NO_ERROR && context.authParams.allowedModes==HTTP_AUTH_MODE_BASIC; */
 /*@ assert still_unwritten: !\initialized(&context.authParams.selectedMode); */
 context.authParams.username[0]=first;context.authParams.selectedMode=old;
 if(value<HTTP_AUTH_MODE_BASIC)result=httpClientSetAllowedAuthModes(&context,value);
 else if(value>HTTP_AUTH_MODE_BASIC)result=httpClientSetAllowedAuthModes(&context,value);
 else if(first<0)result=httpClientSetAllowedAuthModes(&context,value);
 else if(first==0)result=httpClientSetAllowedAuthModes(&context,value);
 else result=httpClientSetAllowedAuthModes(&context,value);
 /*@ assert exact_code: result==NO_ERROR; */
 /*@ assert exact_value: context.authParams.allowedModes==value; */
 /*@ assert exact_selection: context.authParams.selectedMode==(value==HTTP_AUTH_MODE_BASIC && first!=0?HTTP_AUTH_MODE_BASIC:old); */
 /*@ assert selected_initialized: \initialized(&context.authParams.selectedMode); */
 /*@ assert username_preserved: context.authParams.username[0]==first; */
 context.authParams.username[0]='x';result=httpClientSetAllowedAuthModes(&context,HTTP_AUTH_MODE_BASIC);
 /*@ assert basic_selected: result==NO_ERROR && context.authParams.selectedMode==HTTP_AUTH_MODE_BASIC; */
 result=httpClientSetAllowedAuthModes(&context,UINT32_MAX);
 /*@ assert all_modes_preserve: result==NO_ERROR && context.authParams.allowedModes==UINT32_MAX && context.authParams.selectedMode==HTTP_AUTH_MODE_BASIC; */
 /*@ assert username_tail: !\initialized(&context.authParams.username[1]); */
 /*@ assert password_unwritten: !\initialized(&context.authParams.password[0]); */
 /*@ assert callback_unwritten: !\initialized(&context.randCallback); */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
}
