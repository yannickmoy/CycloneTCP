#include "sntp/sntp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout layout");
_Static_assert(sizeof(NtpVersion)==4 && (NtpVersion)-1>0,"Full enum domain");
void proofEvaGeneratedEntry(void) {
 SntpClientContext context;NtpVersion value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timeout=marker;
 error_t result=sntpClientSetVersion(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=sntpClientSetVersion(&context+1,0);
 /*@ assert invalid_one_past: result==ERROR_INVALID_VERSION; */
 /*@ assert version_unwritten: !\initialized(&context.version); */
 if(value<NTP_VERSION_3)result=sntpClientSetVersion(&context,value);
 else if(value>NTP_VERSION_4)result=sntpClientSetVersion(&context,value);
 else result=sntpClientSetVersion(&context,value);
 /*@ assert exact_code: result==(value==NTP_VERSION_3 || value==NTP_VERSION_4?NO_ERROR:ERROR_INVALID_VERSION); */
 /*@ assert exact_version: value==NTP_VERSION_3 || value==NTP_VERSION_4 ==> context.version==value; */
 result=sntpClientSetVersion(&context,NTP_VERSION_3);
 /*@ assert version_three: result==NO_ERROR && context.version==NTP_VERSION_3; */
 result=sntpClientSetVersion(&context,NTP_VERSION_4);
 /*@ assert version_four: result==NO_ERROR && context.version==NTP_VERSION_4; */
 result=sntpClientSetVersion(&context,UINT32_MAX);
 /*@ assert rejected_preserves: result==ERROR_INVALID_VERSION && context.version==NTP_VERSION_4; */
 /*@ assert marker: context.timeout==marker; */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert message_unwritten: !\initialized(&context.message[0]); */
}
