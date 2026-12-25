#include "lldp/lldp.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;LldpAgentSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 LldpAgentSettings *settings=&box.settings;
 /*@ assert unwritten_task_stackSize: !\initialized(&settings->task.stackSize); */
 /*@ assert unwritten_task_priority: !\initialized(&settings->task.priority); */
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_numPorts: !\initialized(&settings->numPorts); */
 /*@ assert unwritten_ports: !\initialized(&settings->ports); */
 /*@ assert unwritten_numNeighbors: !\initialized(&settings->numNeighbors); */
 /*@ assert unwritten_neighbors: !\initialized(&settings->neighbors); */
 /*@ assert unwritten_sendCallback: !\initialized(&settings->sendCallback); */
 /*@ assert unwritten_receiveCallback: !\initialized(&settings->receiveCallback); */
 /*@ assert unwritten_tickCallback: !\initialized(&settings->tickCallback); */
 lldpGetDefaultSettings(settings);
 /*@ assert default_task_stackSize: settings->task.stackSize==LLDP_TASK_STACK_SIZE && \initialized(&settings->task.stackSize); */
 /*@ assert default_task_priority: settings->task.priority==LLDP_TASK_PRIORITY && \initialized(&settings->task.priority); */
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_numPorts: settings->numPorts==0 && \initialized(&settings->numPorts); */
 /*@ assert default_ports: settings->ports==\null && \initialized(&settings->ports); */
 /*@ assert default_numNeighbors: settings->numNeighbors==0 && \initialized(&settings->numNeighbors); */
 /*@ assert default_neighbors: settings->neighbors==\null && \initialized(&settings->neighbors); */
 /*@ assert default_sendCallback: settings->sendCallback==\null && \initialized(&settings->sendCallback); */
 /*@ assert default_receiveCallback: settings->receiveCallback==\null && \initialized(&settings->receiveCallback); */
 /*@ assert default_tickCallback: settings->tickCallback==\null && \initialized(&settings->tickCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->task.stackSize=0;
 settings->task.priority=0;
 settings->numPorts=1;
 settings->numNeighbors=1;
 lldpGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->task.stackSize==LLDP_TASK_STACK_SIZE && settings->task.priority==LLDP_TASK_PRIORITY && settings->interface==\null && settings->numPorts==0 && settings->ports==\null && settings->numNeighbors==0 && settings->neighbors==\null && settings->sendCallback==\null && settings->receiveCallback==\null && settings->tickCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
