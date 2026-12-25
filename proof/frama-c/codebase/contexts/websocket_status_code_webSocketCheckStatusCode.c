#include "web_socket/web_socket_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint16_t code=Frama_C_interval(0,UINT16_MAX);bool_t result=webSocketCheckStatusCode(code);
 /*@ assert exact: result==((1000<=code<=1003 || 1007<=code<=1011 || code>=3000)?TRUE:FALSE); */
 result=webSocketCheckStatusCode(0);
 /*@ assert code_0: result==0; */
 result=webSocketCheckStatusCode(999);
 /*@ assert code_999: result==0; */
 result=webSocketCheckStatusCode(1000);
 /*@ assert code_1000: result==1; */
 result=webSocketCheckStatusCode(1001);
 /*@ assert code_1001: result==1; */
 result=webSocketCheckStatusCode(1002);
 /*@ assert code_1002: result==1; */
 result=webSocketCheckStatusCode(1003);
 /*@ assert code_1003: result==1; */
 result=webSocketCheckStatusCode(1004);
 /*@ assert code_1004: result==0; */
 result=webSocketCheckStatusCode(1005);
 /*@ assert code_1005: result==0; */
 result=webSocketCheckStatusCode(1006);
 /*@ assert code_1006: result==0; */
 result=webSocketCheckStatusCode(1007);
 /*@ assert code_1007: result==1; */
 result=webSocketCheckStatusCode(1008);
 /*@ assert code_1008: result==1; */
 result=webSocketCheckStatusCode(1009);
 /*@ assert code_1009: result==1; */
 result=webSocketCheckStatusCode(1010);
 /*@ assert code_1010: result==1; */
 result=webSocketCheckStatusCode(1011);
 /*@ assert code_1011: result==1; */
 result=webSocketCheckStatusCode(1012);
 /*@ assert code_1012: result==0; */
 result=webSocketCheckStatusCode(1015);
 /*@ assert code_1015: result==0; */
 result=webSocketCheckStatusCode(2999);
 /*@ assert code_2999: result==0; */
 result=webSocketCheckStatusCode(3000);
 /*@ assert code_3000: result==1; */
 result=webSocketCheckStatusCode(4999);
 /*@ assert code_4999: result==1; */
 result=webSocketCheckStatusCode(5000);
 /*@ assert code_5000: result==1; */
 result=webSocketCheckStatusCode(65535);
 /*@ assert code_65535: result==1; */
}
