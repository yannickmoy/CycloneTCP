#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10 && MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed table profile");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;char_t query[3]={'b',0,0};error_t result;
 context.topicTable[0].topicName[0]=0;
 /*@ assert initial_first_match: proofMqttSnFirstTopicMatch(&context,&query[1],0); */
 /*@ assert initial_prefix: \forall integer j; 0<=j<10 && (\forall integer k; 0<=k<j ==> strcmp(&context.topicTable[k].topicName[0],&query[1])!=0) ==> j==0; */
 result=mqttSnClientDeleteTopic(&context,query+1);
 /*@ assert empty_match: result==NO_ERROR && context.topicTable[0].topicName[0]==0; */
 /*@ assert empty_suffix_unread: !\initialized(&context.topicTable[1].topicName[0]) && !\initialized(&context.topicTable[0].topicId); */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 result=mqttSnClientDeleteTopic(&context,query);
 /*@ assert not_found: result==ERROR_NOT_FOUND; */
 /*@ assert miss_frame: \forall integer j; 0<=j<10 ==> context.topicTable[j].topicName[0]=='a' && context.topicTable[j].topicName[1]==0; */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 context.topicTable[2].topicName[0]='b';context.topicTable[7].topicName[0]='b';
 result=mqttSnClientDeleteTopic(&context,query);
 /*@ assert first_duplicate: result==NO_ERROR && context.topicTable[2].topicName[0]==0 && context.topicTable[7].topicName[0]=='b'; */
 /*@ assert external_input_frame: query[0]=='b' && query[1]==0; */
 /*@ assert preserved_suffix: context.topicTable[2].topicName[1]==0 && !\initialized(&context.topicTable[2].topicName[2]); */
 /*@ assert ids_unread: !\initialized(&context.topicTable[2].topicId) && !\initialized(&context.topicTable[7].topicId); */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 context.topicTable[2].topicName[0]=0;context.topicTable[7].topicName[0]='b';
 result=mqttSnClientDeleteTopic(&context,context.topicTable[7].topicName);
 /*@ assert self_alias: result==NO_ERROR && context.topicTable[7].topicName[0]==0; */
 /*@ assert other_empty_preserved: context.topicTable[2].topicName[0]==0 && context.topicTable[0].topicName[0]=='a'; */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 context.topicTable[2].topicName[0]=0;context.topicTable[7].topicName[0]=0;
 result=mqttSnClientDeleteTopic(&context,context.topicTable[7].topicName);
 /*@ assert empty_alias_first: result==NO_ERROR && context.topicTable[2].topicName[0]==0 && context.topicTable[7].topicName[0]==0; */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 int selected=Frama_C_interval(0,9);
 if(selected==0){context.topicTable[0].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[0].topicName);}
 else if(selected==1){context.topicTable[1].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[1].topicName);}
 else if(selected==2){context.topicTable[2].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[2].topicName);}
 else if(selected==3){context.topicTable[3].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[3].topicName);}
 else if(selected==4){context.topicTable[4].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[4].topicName);}
 else if(selected==5){context.topicTable[5].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[5].topicName);}
 else if(selected==6){context.topicTable[6].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[6].topicName);}
 else if(selected==7){context.topicTable[7].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[7].topicName);}
 else if(selected==8){context.topicTable[8].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[8].topicName);}
 else {context.topicTable[9].topicName[0]='b';result=mqttSnClientDeleteTopic(&context,context.topicTable[9].topicName);}

 /*@ assert selected_alias: result==NO_ERROR && context.topicTable[selected].topicName[0]==0; */
 /*@ assert selected_frame: \forall integer j; 0<=j<10 && j!=selected ==> context.topicTable[j].topicName[0]=='a'; */
 /*@ assert settings_unread: !\initialized(&context.state); */
}
