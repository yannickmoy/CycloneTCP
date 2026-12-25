#include "snmp/snmp_agent.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;SnmpAgentSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 SnmpAgentSettings *settings=&box.settings;
 /*@ assert unwritten_task_stackSize: !\initialized(&settings->task.stackSize); */
 /*@ assert unwritten_task_priority: !\initialized(&settings->task.priority); */
 /*@ assert unwritten_netContext: !\initialized(&settings->netContext); */
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_versionMin: !\initialized(&settings->versionMin); */
 /*@ assert unwritten_versionMax: !\initialized(&settings->versionMax); */
 /*@ assert unwritten_port: !\initialized(&settings->port); */
 /*@ assert unwritten_trapPort: !\initialized(&settings->trapPort); */
 /*@ assert unwritten_randCallback: !\initialized(&settings->randCallback); */
 snmpAgentGetDefaultSettings(settings);
 /*@ assert default_task_stackSize: settings->task.stackSize==SNMP_AGENT_STACK_SIZE && \initialized(&settings->task.stackSize); */
 /*@ assert default_task_priority: settings->task.priority==SNMP_AGENT_PRIORITY && \initialized(&settings->task.priority); */
 /*@ assert default_netContext: settings->netContext==\null && \initialized(&settings->netContext); */
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_versionMin: settings->versionMin==SNMP_VERSION_1 && \initialized(&settings->versionMin); */
 /*@ assert default_versionMax: settings->versionMax==SNMP_VERSION_3 && \initialized(&settings->versionMax); */
 /*@ assert default_port: settings->port==SNMP_PORT && \initialized(&settings->port); */
 /*@ assert default_trapPort: settings->trapPort==SNMP_TRAP_PORT && \initialized(&settings->trapPort); */
 /*@ assert default_randCallback: settings->randCallback==\null && \initialized(&settings->randCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->task.stackSize=0;
 settings->task.priority=0;
 settings->versionMin=0;
 settings->versionMax=0;
 settings->port=0;
 settings->trapPort=0;
 snmpAgentGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->task.stackSize==SNMP_AGENT_STACK_SIZE && settings->task.priority==SNMP_AGENT_PRIORITY && settings->netContext==\null && settings->interface==\null && settings->versionMin==SNMP_VERSION_1 && settings->versionMax==SNMP_VERSION_3 && settings->port==SNMP_PORT && settings->trapPort==SNMP_TRAP_PORT && settings->randCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
