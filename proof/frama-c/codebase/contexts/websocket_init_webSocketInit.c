#include "web_socket/web_socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(CHAR_MIN==-128 && CHAR_MAX==127,"Signed char profile");
static error_t proofRand(uint8_t *data,size_t length){return NO_ERROR;}
void proofEvaGeneratedEntry(void){
 char marker=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 webSockRandCallback=proofRand;
 error_t e0=webSocketInit();
 /*@ assert status_0: e0==NO_ERROR; */
 /*@ assert initialized_0: \initialized((char *)webSocketTable+(0..sizeof(webSocketTable)-1)); */
 /*@ assert zero_0: \forall integer k; 0<=k<sizeof(webSocketTable) ==> ((char *)webSocketTable)[k]==0; */
 /*@ assert callback_0: webSockRandCallback==proofRand; */
 osMemset(webSocketTable,marker,sizeof webSocketTable);
 webSockRandCallback=NULL;
 error_t e1=webSocketInit();
 /*@ assert status_1: e1==NO_ERROR; */
 /*@ assert initialized_1: \initialized((char *)webSocketTable+(0..sizeof(webSocketTable)-1)); */
 /*@ assert zero_1: \forall integer k; 0<=k<sizeof(webSocketTable) ==> ((char *)webSocketTable)[k]==0; */
 /*@ assert callback_1: webSockRandCallback==\null; */
 webSockRandCallback=proofRand;
 error_t e2=webSocketInit();
 /*@ assert status_2: e2==NO_ERROR; */
 /*@ assert initialized_2: \initialized((char *)webSocketTable+(0..sizeof(webSocketTable)-1)); */
 /*@ assert zero_2: \forall integer k; 0<=k<sizeof(webSocketTable) ==> ((char *)webSocketTable)[k]==0; */
 /*@ assert callback_2: webSockRandCallback==proofRand; */
}
