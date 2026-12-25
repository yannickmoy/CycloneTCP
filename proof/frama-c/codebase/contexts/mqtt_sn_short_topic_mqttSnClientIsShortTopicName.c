#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
_Static_assert(sizeof(char_t)==1 && CHAR_BIT==8,"Reviewed octet characters");
void proofEvaGeneratedEntry(void) {
 bool_t result;
 char_t empty[4];empty[0]=0;
 result=mqttSnClientIsShortTopicName(empty);
 /*@ assert empty_false: result==FALSE; */
 /*@ assert empty_suffix_unread: !\initialized(&empty[1]); */
 char_t one[4];one[0]=(char_t)Frama_C_interval(1,255);one[1]=0;
 result=mqttSnClientIsShortTopicName(one);
 /*@ assert one_false: result==FALSE; */
 /*@ assert one_suffix_unread: !\initialized(&one[2]); */
 char_t two[4];char_t a=(char_t)Frama_C_interval(0,255),b=(char_t)Frama_C_interval(0,255);two[0]=a;two[1]=b;two[2]=0;
 result=mqttSnClientIsShortTopicName(two);
 /*@ assert pair_exact: result==((a!=0 && b!=0 && a!='#' && a!='+' && b!='#' && b!='+')?TRUE:FALSE); */
 /*@ assert pair_frame: two[0]==a && two[1]==b && two[2]==0; */
 /*@ assert pair_suffix_unread: !\initialized(&two[3]); */
 char_t longer[5];longer[0]=(char_t)Frama_C_interval(1,255);longer[1]=(char_t)Frama_C_interval(1,255);longer[2]=(char_t)Frama_C_interval(1,255);longer[3]=0;
 result=mqttSnClientIsShortTopicName(longer);
 /*@ assert longer_false: result==FALSE; */
 /*@ assert longer_suffix_unread: !\initialized(&longer[4]); */
 char_t wild[3];wild[0]='#';wild[1]=(char_t)Frama_C_interval(0,255);wild[2]=0;
 result=mqttSnClientIsShortTopicName(wild);
 /*@ assert hash_false: result==FALSE; */
 wild[0]='+';result=mqttSnClientIsShortTopicName(wild);
 /*@ assert plus_false: result==FALSE; */
 const char_t high[3]={(char_t)0x80,(char_t)0xFF,0};
 result=mqttSnClientIsShortTopicName(high);
 /*@ assert high_bytes_allowed: result==TRUE; */
}
