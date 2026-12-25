#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 systime_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=httpClientSetTimeout(NULL,value);
 /*@ assert null_rejected: error==ERROR_INVALID_PARAMETER; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 error=httpClientSetTimeout(&context,value);
 /*@ assert exact_timeout: error==NO_ERROR && context.timeout==value; */
 /*@ assert timeout_initialized: \initialized(&context.timeout); */
 error=httpClientSetTimeout(&context,0U);
 /*@ assert timeout_0: error==NO_ERROR && context.timeout==0; */
 error=httpClientSetTimeout(&context,4294967295U);
 /*@ assert timeout_4294967295: error==NO_ERROR && context.timeout==4294967295; */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
