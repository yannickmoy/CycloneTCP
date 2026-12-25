#include "mqtt_sn/mqtt_sn_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(IpAddr)==24 && sizeof(size_t)==8,"Reviewed dual-stack IP address without padding");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;IpAddr source;error_t result;uint16_t port=(uint16_t)Frama_C_interval(0,65535);
 result=mqttSnClientSetGateway(NULL,NULL,port);
 /*@ assert both_null: result==ERROR_INVALID_PARAMETER; */
 result=mqttSnClientSetGateway(NULL,&source,port);
 /*@ assert null_context: result==ERROR_INVALID_PARAMETER; */
 result=mqttSnClientSetGateway(NULL,&source+1,port);
 /*@ assert one_past_source: result==ERROR_INVALID_PARAMETER; */
 result=mqttSnClientSetGateway(&context,NULL,port);
 /*@ assert null_source: result==ERROR_INVALID_PARAMETER; */
 result=mqttSnClientSetGateway(&context+1,NULL,port);
 /*@ assert one_past_context: result==ERROR_INVALID_PARAMETER; */
 /*@ assert source_unread: !\initialized(&source.length); */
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
 result=mqttSnClientSetGateway(&context,&source,port);
 /*@ assert success: result==NO_ERROR; */
 /*@ assert exact_copy: context.gwIpAddr==source; */
 /*@ assert exact_port: context.gwPort==port; */
 /*@ assert initialized_address: \initialized(&context.gwIpAddr); */
 /*@ assert initialized_port: \initialized(&context.gwPort); */
 /*@ assert unrelated_unread: !\initialized(&context.state); */
 result=mqttSnClientSetGateway(&context,&context.gwIpAddr,0);
 /*@ assert self_copy: result==NO_ERROR && context.gwIpAddr==source; */
 /*@ assert zero_port: context.gwPort==0; */
 source.length=SIZE_MAX;
 result=mqttSnClientSetGateway(&context,&source,65535);
 /*@ assert maximum_length: result==NO_ERROR && context.gwIpAddr.length==SIZE_MAX; */
 /*@ assert maximum_port: context.gwPort==65535; */
}
