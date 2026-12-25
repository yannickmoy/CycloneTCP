#include "echo/echo_server.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 EchoServerContext context;
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 echoServerDeinit(NULL);
 echoServerDeinit(&context);
 /*@ assert initialized_0: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_0: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
 osMemset(&context,pattern,sizeof context);
 echoServerDeinit(&context);
 /*@ assert initialized_1: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_1: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
 echoServerDeinit(&context);
 /*@ assert initialized_2: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_2: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
}
