#include "coap/coap_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetContext net;CoapClientContext context;context.netContext=&net;
 uint8_t bytes[sizeof(CoapMessageHeader)+15];CoapMessageHeader *header=(CoapMessageHeader *)bytes;
 header->tokenLen=0;net.running=Frama_C_interval(INT_MIN,INT_MAX);
 coapClientGenerateToken(&context,header);
 /*@ assert zero_state_unwritten: !\initialized(&net.randState.s[0]); */
 /*@ assert zero_entropy_unwritten: !\initialized(&net.entropy); */
 /*@ assert zero_output_unwritten: !\initialized(bytes+4); */
 for(unsigned j=0;j<36;j++)net.randState.s[j]=(uint8_t)Frama_C_interval(0,255);
 net.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint8_t length=(uint8_t)Frama_C_interval(0,15);header->tokenLen=length;
 coapClientGenerateToken(&context,header);
 /*@ assert output_initialized: \initialized(bytes+(4..4+length-1)); */
 /*@ assert state_initialized: \initialized(net.randState.s+(0..35)); */
 /*@ assert length_frame: header->tokenLen==length; */
 /*@ assert code_unwritten: !\initialized(bytes+1); */
 /*@ assert context_other_unwritten: !\initialized(&context.mid); */
 static const NetContext readonly={.running=1};context.netContext=(NetContext *)&readonly;header->tokenLen=0;
 coapClientGenerateToken(&context,header);
 /*@ assert readonly_zero: readonly.running==1; */
}
