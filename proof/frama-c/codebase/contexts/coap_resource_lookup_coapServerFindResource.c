#include "coap/coap_server_observe.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 CoapServerContext context;CoapResource entries[5];char query[2];
 context.numResources=0;
 CoapResource *result=coapServerFindResource(&context,NULL);
 /*@ assert zero_count_null: result==\null; */
 /*@ assert zero_pointer_unwritten: !\initialized(&context.resources); */
 entries[0].uri[0]=0;
 entries[1].uri[0]=0;
 entries[2].uri[0]=0;
 entries[3].uri[0]=0;
 entries[4].uri[0]=0;
 context.numResources=5;context.resources=entries;result=coapServerFindResource(&context,NULL);
 /*@ assert inactive_null: result==\null; */
 /*@ assert inactive_suffix_unwritten: !\initialized(&entries[4].uri[1]); */
 /*@ assert data_unwritten: !\initialized(&entries[0].dataLen); */
 entries[0].uri[0]=(char)Frama_C_interval(0,255);entries[0].uri[1]=0;
 entries[1].uri[0]=(char)Frama_C_interval(0,255);entries[1].uri[1]=0;
 entries[2].uri[0]=(char)Frama_C_interval(0,255);entries[2].uri[1]=0;
 entries[3].uri[0]=(char)Frama_C_interval(0,255);entries[3].uri[1]=0;
 entries[4].uri[0]=(char)Frama_C_interval(0,255);entries[4].uri[1]=0;
 unsigned int count=(unsigned int)Frama_C_interval(0,5);context.numResources=count;query[0]=(char)Frama_C_interval(0,255);query[1]=0;
 CoapResource *expected=(count>0 && query[0]!=0 && entries[0].uri[0]==query[0])?&entries[0]:(count>1 && query[0]!=0 && entries[1].uri[0]==query[0])?&entries[1]:(count>2 && query[0]!=0 && entries[2].uri[0]==query[0])?&entries[2]:(count>3 && query[0]!=0 && entries[3].uri[0]==query[0])?&entries[3]:(count>4 && query[0]!=0 && entries[4].uri[0]==query[0])?&entries[4]:NULL;
 result=coapServerFindResource(&context,query);
 /*@ assert exact_first: result==expected; */
 /*@ assert count_frame: context.numResources==count; */
 /*@ assert pointer_frame: context.resources==entries; */
 /*@ assert other_fields_unwritten: !\initialized(&context.interface); */
 /*@ assert entry_state_unwritten: !\initialized(&entries[3].seqNum); */
 expected=(count>0 && entries[2].uri[0]!=0 && entries[0].uri[0]==entries[2].uri[0])?&entries[0]:(count>1 && entries[2].uri[0]!=0 && entries[1].uri[0]==entries[2].uri[0])?&entries[1]:(count>2 && entries[2].uri[0]!=0 && entries[2].uri[0]==entries[2].uri[0])?&entries[2]:(count>3 && entries[2].uri[0]!=0 && entries[3].uri[0]==entries[2].uri[0])?&entries[3]:(count>4 && entries[2].uri[0]!=0 && entries[4].uri[0]==entries[2].uri[0])?&entries[4]:NULL;
 result=coapServerFindResource(&context,entries[2].uri);
 /*@ assert alias_first: result==expected; */
 /*@ assert alias_state_unwritten: !\initialized(&entries[3].seqNum); */
}
