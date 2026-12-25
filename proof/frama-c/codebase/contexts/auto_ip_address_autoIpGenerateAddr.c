#include "ipv4/auto_ip_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 AutoIpContext context;NetContext net;context.netContext=&net;
 net.randState.s[0]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[1]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[2]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[3]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[4]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[5]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[6]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[7]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[8]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[9]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[10]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[11]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[12]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[13]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[14]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[15]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[16]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[17]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[18]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[19]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[20]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[21]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[22]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[23]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[24]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[25]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[26]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[27]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[28]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[29]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[30]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[31]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[32]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[33]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[34]=(uint8_t)Frama_C_interval(0,255);
 net.randState.s[35]=(uint8_t)Frama_C_interval(0,255);
 uint32_t entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);net.entropy=entropy;
 autoIpGenerateAddr(&context);
 /*@ assert output_initialized: \initialized(&context.linkLocalAddr); */
 /*@ assert address_bounds: NTOHL(AUTO_IP_ADDR_MIN) <= NTOHL(context.linkLocalAddr) <= NTOHL(AUTO_IP_ADDR_MAX); */
 /*@ assert state_initialized: \initialized(net.randState.s + (0 .. 35)); */
 /*@ assert entropy_frame: net.entropy==entropy; */
 /*@ assert net_pointer_frame: context.netContext==&net; */
 /*@ assert interface_unwritten: !\initialized(&context.interface); */
 /*@ assert state_unwritten: !\initialized(&context.state); */
 /*@ assert timestamp_unwritten: !\initialized(&context.timestamp); */
 /*@ assert net_running_unwritten: !\initialized(&net.running); */
 /*@ assert net_interfaces_unwritten: !\initialized(&net.interfaces); */
}
