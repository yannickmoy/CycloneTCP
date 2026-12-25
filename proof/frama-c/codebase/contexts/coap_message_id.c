#include "coap/coap_client_misc.c"
#include <__fc_builtin.h>
#include <stddef.h>
void proofEvaGeneratedEntry(void) {
 CoapClientContext context;
 CoapMessageHeader header;
 uint16_t old=Frama_C_interval(0,65535);
 context.mid=old;
 coapClientGenerateMessageId(&context,&header);
 /*@ assert next_id: context.mid == (uint16_t)(old+1); */
 /*@ assert network_id: header.mid == (uint16_t)HTONS(old); */
 /*@ assert context_initialized: \initialized(&context.mid); */
 /*@ assert header_initialized: \initialized(&header.mid); */
 /*@ assert unrelated_context_unwritten: !\initialized(&context.tokenLen); */
 /*@ assert unrelated_header_unwritten: !\initialized(&header.code); */
 context.mid=65535;
 coapClientGenerateMessageId(&context,&header);
 /*@ assert wraparound: context.mid == 0 && header.mid == 65535; */
 context.mid=0;
 coapClientGenerateMessageId(&context,&header);
 /*@ assert zero_id: context.mid == 1 && header.mid == 0; */
 context.mid=0x1234;
 CoapMessageHeader *same=(CoapMessageHeader *)((unsigned char *)&context + offsetof(CoapClientContext,mid) - offsetof(CoapMessageHeader,mid));
 coapClientGenerateMessageId(&context,same);
 /*@ assert exact_overlap: context.mid == (uint16_t)(HTONS(0x1234)+1); */
 /*@ assert overlap_initialized: \initialized(&context.mid); */
 context.mid=0x12FF;
 CoapMessageHeader *partial=(CoapMessageHeader *)((unsigned char *)&context + offsetof(CoapClientContext,mid) - offsetof(CoapMessageHeader,mid) + 1);
 coapClientGenerateMessageId(&context,partial);
 /*@ assert partial_context_initialized: \initialized(&context.mid); */
 /*@ assert partial_header_initialized: \initialized(&partial->mid); */
}
