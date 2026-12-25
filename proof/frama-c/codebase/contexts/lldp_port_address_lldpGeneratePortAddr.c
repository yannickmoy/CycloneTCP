#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpPortEntry port;LldpAgentContext context;NetInterface interface;port.context=&context;context.interface=&interface;
 uint8_t b0=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[0]=b0;
 uint8_t b1=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[1]=b1;
 uint8_t b2=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[2]=b2;
 uint8_t b3=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[3]=b3;
 uint8_t b4=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[4]=b4;
 uint8_t b5=(uint8_t)Frama_C_interval(0,255);interface.macAddr.b[5]=b5;
 context.numPorts=(uint_t)Frama_C_interval(0,1);
 lldpGeneratePortAddr(&port);
 /*@ assert copy_initialized: \initialized(port.macAddr.b + (0 .. 5)); */
 /*@ assert copy_exact: port.macAddr.b[0]==b0 && port.macAddr.b[1]==b1 && port.macAddr.b[2]==b2 && port.macAddr.b[3]==b3 && port.macAddr.b[4]==b4 && port.macAddr.b[5]==b5; */
 /*@ assert index_unwritten: !\initialized(&port.portIndex); */
 uint8_t index=(uint8_t)Frama_C_interval(0,255);port.portIndex=index;
 context.numPorts=(uint_t)Frama_C_unsigned_long_long_interval(2,UINT_MAX);
 lldpGeneratePortAddr(&port);
 /*@ assert multiple_initialized: \initialized(port.macAddr.b + (0 .. 5)); */
 /*@ assert last_byte: port.macAddr.b[5]==(b5+index)%256; */
 /*@ assert index_frame: port.portIndex==index; */
 /*@ assert source_frame: interface.macAddr.b[0]==b0 && interface.macAddr.b[1]==b1 && interface.macAddr.b[2]==b2 && interface.macAddr.b[3]==b3 && interface.macAddr.b[4]==b4 && interface.macAddr.b[5]==b5; */
 /*@ assert pointers_frame: port.context==&context && context.interface==&interface; */
 /*@ assert unused_port_unwritten: !\initialized(&port.adminStatus); */
 /*@ assert unused_context_unwritten: !\initialized(&context.running); */
 /*@ assert unused_interface_unwritten: !\initialized(&interface.linkState); */
}
