#include "syslog/syslog_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar domains");
void proofEvaGeneratedEntry(void) {
 SyslogClientContext context;NetInterface interfaces[2];
 NetInterface *selected=Frama_C_interval(0,1)?interfaces:interfaces+1;
 error_t result=syslogClientBindToInterface(NULL,selected);
 /*@ assert absent: result==ERROR_INVALID_PARAMETER; */
 result=syslogClientBindToInterface(&context,NULL);
 /*@ assert null_pointer: result==NO_ERROR && context.interface==\null; */
 /*@ assert initialized: \initialized(&context.interface); */
 result=syslogClientBindToInterface(&context,selected);
 /*@ assert exact: result==NO_ERROR && context.interface==selected; */
 result=syslogClientBindToInterface(&context,interfaces+2);
 /*@ assert one_past: result==NO_ERROR && context.interface==interfaces+2; */
 /*@ assert unread: !\initialized(&context.socket); */
 /*@ assert pointees_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
}
