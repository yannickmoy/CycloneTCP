#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NET_RTOS_SUPPORT==DISABLED && OS_INVALID_TASK_ID==0,"Reviewed no-RTOS task configuration");
void proofEvaGeneratedEntry(void) {
NetContext context;error_t result;
 result=netStart(NULL);
 /*@ assert null_result: result==ERROR_INVALID_PARAMETER; */
 context.running=0;result=netStart(&context);
 /*@ assert start_result: result==NO_ERROR; */
 /*@ assert started: context.running==1 && context.stop==0 && context.taskId==1; */
 /*@ assert params_unwritten: !\initialized(&context.taskParams.stackSize) && !\initialized(&context.taskParams.priority); */
 result=netStart(&context);
 /*@ assert second_result: result==ERROR_ALREADY_RUNNING; */
 /*@ assert second_frame: context.running==1 && context.stop==0 && context.taskId==1; */
 {
 NetContext another;another.running=Frama_C_interval(INT32_MIN,-1);
 int_t before=another.running;
 result=netStart(&another);
 /*@ assert negative_result: result==ERROR_ALREADY_RUNNING && another.running==before; */
 /*@ assert negative_unwritten: !\initialized(&another.stop) && !\initialized(&another.taskId); */
 }
 {
 NetContext another;another.running=Frama_C_interval(1,INT32_MAX);
 int_t before=another.running;
 result=netStart(&another);
 /*@ assert positive_result: result==ERROR_ALREADY_RUNNING && another.running==before; */
 /*@ assert positive_unwritten: !\initialized(&another.stop) && !\initialized(&another.taskId); */
 }
 /*@ assert entropy_unwritten: !\initialized(&context.entropy); */

}
