#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
_Static_assert(sizeof(HttpVersion)==4 && (HttpVersion)-1>0 && HTTP_VERSION_1_0==256 && HTTP_VERSION_1_1==257,"Reviewed version domain");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 HttpVersion version=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=httpClientSetVersion(NULL,version);
 /*@ assert null_priority: error==ERROR_INVALID_PARAMETER; */
 error=httpClientSetVersion(&context+1,0);
 /*@ assert one_past_bad_version: error==ERROR_INVALID_VERSION; */
 /*@ assert version_unwritten: !\initialized(&context.version); */
 HttpVersion lower=Frama_C_unsigned_long_long_interval(0,255);
 error=httpClientSetVersion(&context,lower);
 /*@ assert lower_versions_rejected: error==ERROR_INVALID_VERSION && !\initialized(&context.version); */
 HttpVersion upper=Frama_C_unsigned_long_long_interval(258,UINT32_MAX);
 error=httpClientSetVersion(&context,upper);
 /*@ assert upper_versions_rejected: error==ERROR_INVALID_VERSION && !\initialized(&context.version); */
 HttpVersion supported=Frama_C_unsigned_long_long_interval(256,257);
 error=httpClientSetVersion(&context,supported);
 /*@ assert supported_versions_stored: error==NO_ERROR && context.version==supported && \initialized(&context.version); */
 error=httpClientSetVersion(&context,HTTP_VERSION_1_0);
 /*@ assert version_10: error==NO_ERROR && context.version==HTTP_VERSION_1_0; */
 error=httpClientSetVersion(&context,HTTP_VERSION_1_1);
 /*@ assert version_11: error==NO_ERROR && context.version==HTTP_VERSION_1_1; */
 error=httpClientSetVersion(&context,UINT32_MAX);
 /*@ assert invalid_preserves_version: error==ERROR_INVALID_VERSION && context.version==HTTP_VERSION_1_1; */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
