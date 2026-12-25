#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.statusCode=value;
 uint_t result=httpClientGetStatus(NULL);
 /*@ assert null_returns_zero: result==0; */
 result=httpClientGetStatus(&context);
 /*@ assert exact_status: result==value; */
 /*@ assert status_preserved: context.statusCode==value; */
 context.statusCode=0U;result=httpClientGetStatus(&context);
 /*@ assert status_0: result==0; */
 context.statusCode=200U;result=httpClientGetStatus(&context);
 /*@ assert status_200: result==200; */
 context.statusCode=220U;result=httpClientGetStatus(&context);
 /*@ assert status_220: result==220; */
 context.statusCode=999U;result=httpClientGetStatus(&context);
 /*@ assert status_999: result==999; */
 context.statusCode=4294967295U;result=httpClientGetStatus(&context);
 /*@ assert status_4294967295: result==4294967295; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
