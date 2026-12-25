#include "echo/echo_server.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;EchoServerSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 EchoServerSettings *settings=&box.settings;
 /*@ assert unwritten_task_stackSize: !\initialized(&settings->task.stackSize); */
 /*@ assert unwritten_task_priority: !\initialized(&settings->task.priority); */
 /*@ assert unwritten_netContext: !\initialized(&settings->netContext); */
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_port: !\initialized(&settings->port); */
 echoServerGetDefaultSettings(settings);
 /*@ assert default_task_stackSize: settings->task.stackSize==ECHO_SERVER_STACK_SIZE && \initialized(&settings->task.stackSize); */
 /*@ assert default_task_priority: settings->task.priority==ECHO_SERVER_PRIORITY && \initialized(&settings->task.priority); */
 /*@ assert default_netContext: settings->netContext==\null && \initialized(&settings->netContext); */
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_port: settings->port==ECHO_PORT && \initialized(&settings->port); */
 NetInterface interface;settings->interface=&interface+1;
 settings->task.stackSize=0;
 settings->task.priority=0;
 settings->port=0;
 echoServerGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->task.stackSize==ECHO_SERVER_STACK_SIZE && settings->task.priority==ECHO_SERVER_PRIORITY && settings->netContext==\null && settings->interface==\null && settings->port==ECHO_PORT; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
