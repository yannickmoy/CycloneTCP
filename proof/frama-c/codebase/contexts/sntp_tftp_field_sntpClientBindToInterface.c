#include "sntp/sntp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout layout");
void proofEvaGeneratedEntry(void) {
 SntpClientContext context;NetInterface interfaces[2];
 NetInterface *selected=Frama_C_interval(0,1)?interfaces:interfaces+1;
 error_t result=sntpClientBindToInterface(NULL,selected);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=sntpClientBindToInterface(&context,NULL);
 /*@ assert null_interface: result==NO_ERROR && context.interface==\null; */
 /*@ assert initialized: \initialized(&context.interface); */
 result=sntpClientBindToInterface(&context,selected);
 /*@ assert exact_pointer: result==NO_ERROR && context.interface==selected; */
 result=sntpClientBindToInterface(&context,interfaces+2);
 /*@ assert one_past: result==NO_ERROR && context.interface==interfaces+2; */
 /*@ assert target_unwritten: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert network_unwritten: !\initialized(&context.netContext); */
 /*@ assert state_unwritten: !\initialized(&context.state); */
}
