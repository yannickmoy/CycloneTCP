#include "nts/nts_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NTS_CLIENT_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed active NTS port parser profile");
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;uint8_t bytes[4];error_t e;
 size_t short_length=Frama_C_unsigned_long_long_interval(0,1);
 e=ntsClientParseNtpv4PortRecord(NULL,NULL,short_length);
 /*@ assert short_null_error: e==ERROR_INVALID_SYNTAX; */
 e=ntsClientParseNtpv4PortRecord(&context,bytes,short_length);
 /*@ assert short_unwritten_error: e==ERROR_INVALID_SYNTAX; */
 /*@ assert short_no_body_read: !\initialized(&bytes[0]); */
 /*@ assert short_no_port_write: !\initialized(&context.ntpServerPort); */
 e=ntsClientParseNtpv4PortRecord(&context+1,bytes+4,short_length);
 /*@ assert short_one_past_error: e==ERROR_INVALID_SYNTAX; */
 size_t long_length=Frama_C_unsigned_long_long_interval(3,SIZE_MAX);
 e=ntsClientParseNtpv4PortRecord(NULL,NULL,long_length);
 /*@ assert long_null_error: e==ERROR_INVALID_SYNTAX; */
 e=ntsClientParseNtpv4PortRecord(&context,bytes,long_length);
 /*@ assert long_unwritten_error: e==ERROR_INVALID_SYNTAX; */
 /*@ assert long_no_body_read: !\initialized(&bytes[0]); */
 /*@ assert long_no_port_write: !\initialized(&context.ntpServerPort); */
 e=ntsClientParseNtpv4PortRecord(&context+1,bytes+4,long_length);
 /*@ assert long_one_past_error: e==ERROR_INVALID_SYNTAX; */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);bytes[1]=high;bytes[2]=low;
 context.timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);systime_t marker=context.timeout;
 e=ntsClientParseNtpv4PortRecord(&context,bytes+1,2);
 /*@ assert success: e==NO_ERROR; */
 /*@ assert exact: context.ntpServerPort==256*high+low; */
 /*@ assert initialized: \initialized(&context.ntpServerPort); */
 /*@ assert input_frame: bytes[1]==high && bytes[2]==low; */
 /*@ assert unrelated_frame: context.timeout==marker; */
 static const uint8_t readonly[2]={0,0};
 e=ntsClientParseNtpv4PortRecord(&context,readonly,2);
 /*@ assert zero_port: e==NO_ERROR && context.ntpServerPort==0; */
 bytes[0]=255;bytes[1]=255;e=ntsClientParseNtpv4PortRecord(&context,bytes,2);
 /*@ assert maximum_port: e==NO_ERROR && context.ntpServerPort==65535; */
 uint8_t *alias=(uint8_t *)&context.ntpServerPort;alias[0]=0x12;alias[1]=0x34;
 e=ntsClientParseNtpv4PortRecord(&context,alias,2);
 /*@ assert alias_result: e==NO_ERROR && context.ntpServerPort==0x1234; */
 /*@ assert alias_frame: context.timeout==marker; */
}
