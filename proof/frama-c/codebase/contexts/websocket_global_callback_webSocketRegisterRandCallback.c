#include "web_socket/web_socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
extern error_t proofCallbackA(uint8_t *,size_t);
extern error_t proofCallbackB(uint8_t *,size_t);
void proofEvaGeneratedEntry(void) {
 webSockRandCallback=NULL;
 error_t result=webSocketRegisterRandCallback(NULL);
 /*@ assert initial_rejection: result==ERROR_INVALID_PARAMETER && webSockRandCallback==\null; */
 WebSocketRandCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 result=webSocketRegisterRandCallback(callback);
 /*@ assert stored: result==NO_ERROR && webSockRandCallback==callback; */
 /*@ assert initialized: \initialized(&webSockRandCallback); */
 result=webSocketRegisterRandCallback(NULL);
 /*@ assert rejected_preserves: result==ERROR_INVALID_PARAMETER && webSockRandCallback==callback; */
 result=webSocketRegisterRandCallback(proofCallbackA);
 /*@ assert replaced: result==NO_ERROR && webSockRandCallback==proofCallbackA; */
 result=webSocketRegisterRandCallback(proofCallbackB);
 /*@ assert replaced_again: result==NO_ERROR && webSockRandCallback==proofCallbackB; */
}
