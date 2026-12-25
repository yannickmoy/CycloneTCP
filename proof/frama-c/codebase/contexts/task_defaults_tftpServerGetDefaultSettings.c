#include "tftp/tftp_server.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;TftpServerSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 TftpServerSettings *settings=&box.settings;
 /*@ assert unwritten_task_stackSize: !\initialized(&settings->task.stackSize); */
 /*@ assert unwritten_task_priority: !\initialized(&settings->task.priority); */
 /*@ assert unwritten_netContext: !\initialized(&settings->netContext); */
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_port: !\initialized(&settings->port); */
 /*@ assert unwritten_openFileCallback: !\initialized(&settings->openFileCallback); */
 /*@ assert unwritten_writeFileCallback: !\initialized(&settings->writeFileCallback); */
 /*@ assert unwritten_readFileCallback: !\initialized(&settings->readFileCallback); */
 /*@ assert unwritten_closeFileCallback: !\initialized(&settings->closeFileCallback); */
 tftpServerGetDefaultSettings(settings);
 /*@ assert default_task_stackSize: settings->task.stackSize==TFTP_SERVER_STACK_SIZE && \initialized(&settings->task.stackSize); */
 /*@ assert default_task_priority: settings->task.priority==TFTP_SERVER_PRIORITY && \initialized(&settings->task.priority); */
 /*@ assert default_netContext: settings->netContext==\null && \initialized(&settings->netContext); */
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_port: settings->port==TFTP_PORT && \initialized(&settings->port); */
 /*@ assert default_openFileCallback: settings->openFileCallback==\null && \initialized(&settings->openFileCallback); */
 /*@ assert default_writeFileCallback: settings->writeFileCallback==\null && \initialized(&settings->writeFileCallback); */
 /*@ assert default_readFileCallback: settings->readFileCallback==\null && \initialized(&settings->readFileCallback); */
 /*@ assert default_closeFileCallback: settings->closeFileCallback==\null && \initialized(&settings->closeFileCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->task.stackSize=0;
 settings->task.priority=0;
 settings->port=0;
 tftpServerGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->task.stackSize==TFTP_SERVER_STACK_SIZE && settings->task.priority==TFTP_SERVER_PRIORITY && settings->netContext==\null && settings->interface==\null && settings->port==TFTP_PORT && settings->openFileCallback==\null && settings->writeFileCallback==\null && settings->readFileCallback==\null && settings->closeFileCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
