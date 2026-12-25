#include "tftp/tftp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(IpAddr)==24 && sizeof(size_t)==8,"Reviewed dual-stack IP address without padding");
_Static_assert(sizeof(TftpClientState)==4 && (TftpClientState)-1>0,"Reviewed unsigned state representation");
void proofEvaGeneratedEntry(void) {
 TftpClientContext context;IpAddr source;error_t result;uint16_t port=(uint16_t)Frama_C_interval(0,65535);
 result=tftpClientConnect(NULL,NULL,port);
 /*@ assert both_null: result==ERROR_INVALID_PARAMETER; */
 result=tftpClientConnect(NULL,&source,port);
 /*@ assert null_context: result==ERROR_INVALID_PARAMETER; */
 result=tftpClientConnect(NULL,&source+1,port);
 /*@ assert one_past_source: result==ERROR_INVALID_PARAMETER; */
 result=tftpClientConnect(&context,NULL,port);
 /*@ assert null_source: result==ERROR_INVALID_PARAMETER; */
 result=tftpClientConnect(&context+1,NULL,port);
 /*@ assert one_past_context: result==ERROR_INVALID_PARAMETER; */
 /*@ assert source_unread: !\initialized(&source.length); */
 context.state=(TftpClientState)Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 result=tftpClientConnect(&context,&source+1,port);
 /*@ assert wrong_state: result==ERROR_WRONG_STATE; */
 /*@ assert source_still_unread: !\initialized(&source.length); */
 context.state=TFTP_CLIENT_STATE_CLOSED;
 source.length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 source.ipv6Addr.b[0]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[1]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[2]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[3]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[4]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[5]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[6]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[7]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[8]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[9]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[10]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[11]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[12]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[13]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[14]=(uint8_t)Frama_C_interval(0,255);
 source.ipv6Addr.b[15]=(uint8_t)Frama_C_interval(0,255);
 result=tftpClientConnect(&context,&source,port);
 /*@ assert success: result==NO_ERROR; */
 /*@ assert exact_copy: context.serverIpAddr==source; */
 /*@ assert exact_port: context.serverPort==port; */
 /*@ assert initialized_address: \initialized(&context.serverIpAddr); */
 /*@ assert initialized_port: \initialized(&context.serverPort); */
 /*@ assert state_unchanged: context.state==TFTP_CLIENT_STATE_CLOSED; */
 result=tftpClientConnect(&context,&context.serverIpAddr,0);
 /*@ assert self_copy: result==NO_ERROR && context.serverIpAddr==source; */
 /*@ assert zero_port: context.serverPort==0; */
 source.length=SIZE_MAX;
 result=tftpClientConnect(&context,&source,65535);
 /*@ assert maximum_length: result==NO_ERROR && context.serverIpAddr.length==SIZE_MAX; */
 /*@ assert maximum_port: context.serverPort==65535; */
}
