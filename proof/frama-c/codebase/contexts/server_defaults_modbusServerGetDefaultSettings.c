#include "modbus/modbus_server.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;ModbusServerSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 ModbusServerSettings *settings=&box.settings;
 /*@ assert unwritten_task_stackSize: !\initialized(&settings->task.stackSize); */
 /*@ assert unwritten_task_priority: !\initialized(&settings->task.priority); */
 /*@ assert unwritten_netContext: !\initialized(&settings->netContext); */
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_port: !\initialized(&settings->port); */
 /*@ assert unwritten_unitId: !\initialized(&settings->unitId); */
 /*@ assert unwritten_timeout: !\initialized(&settings->timeout); */
 /*@ assert unwritten_openCallback: !\initialized(&settings->openCallback); */
 /*@ assert unwritten_closeCallback: !\initialized(&settings->closeCallback); */
 /*@ assert unwritten_tlsInitCallback: !\initialized(&settings->tlsInitCallback); */
 /*@ assert unwritten_lockCallback: !\initialized(&settings->lockCallback); */
 /*@ assert unwritten_unlockCallback: !\initialized(&settings->unlockCallback); */
 /*@ assert unwritten_readCoilCallback: !\initialized(&settings->readCoilCallback); */
 /*@ assert unwritten_readDiscreteInputCallback: !\initialized(&settings->readDiscreteInputCallback); */
 /*@ assert unwritten_writeCoilCallback: !\initialized(&settings->writeCoilCallback); */
 /*@ assert unwritten_readRegCallback: !\initialized(&settings->readRegCallback); */
 /*@ assert unwritten_readHoldingRegCallback: !\initialized(&settings->readHoldingRegCallback); */
 /*@ assert unwritten_readInputRegCallback: !\initialized(&settings->readInputRegCallback); */
 /*@ assert unwritten_writeRegCallback: !\initialized(&settings->writeRegCallback); */
 /*@ assert unwritten_processPduCallback: !\initialized(&settings->processPduCallback); */
 /*@ assert unwritten_tickCallback: !\initialized(&settings->tickCallback); */
 modbusServerGetDefaultSettings(settings);
 /*@ assert default_task_stackSize: settings->task.stackSize==MODBUS_SERVER_STACK_SIZE && \initialized(&settings->task.stackSize); */
 /*@ assert default_task_priority: settings->task.priority==MODBUS_SERVER_PRIORITY && \initialized(&settings->task.priority); */
 /*@ assert default_netContext: settings->netContext==\null && \initialized(&settings->netContext); */
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_port: settings->port==MODBUS_TCP_PORT && \initialized(&settings->port); */
 /*@ assert default_unitId: settings->unitId==MODBUS_DEFAULT_UNIT_ID && \initialized(&settings->unitId); */
 /*@ assert default_timeout: settings->timeout==MODBUS_SERVER_TIMEOUT && \initialized(&settings->timeout); */
 /*@ assert default_openCallback: settings->openCallback==\null && \initialized(&settings->openCallback); */
 /*@ assert default_closeCallback: settings->closeCallback==\null && \initialized(&settings->closeCallback); */
 /*@ assert default_tlsInitCallback: settings->tlsInitCallback==\null && \initialized(&settings->tlsInitCallback); */
 /*@ assert default_lockCallback: settings->lockCallback==\null && \initialized(&settings->lockCallback); */
 /*@ assert default_unlockCallback: settings->unlockCallback==\null && \initialized(&settings->unlockCallback); */
 /*@ assert default_readCoilCallback: settings->readCoilCallback==\null && \initialized(&settings->readCoilCallback); */
 /*@ assert default_readDiscreteInputCallback: settings->readDiscreteInputCallback==\null && \initialized(&settings->readDiscreteInputCallback); */
 /*@ assert default_writeCoilCallback: settings->writeCoilCallback==\null && \initialized(&settings->writeCoilCallback); */
 /*@ assert default_readRegCallback: settings->readRegCallback==\null && \initialized(&settings->readRegCallback); */
 /*@ assert default_readHoldingRegCallback: settings->readHoldingRegCallback==\null && \initialized(&settings->readHoldingRegCallback); */
 /*@ assert default_readInputRegCallback: settings->readInputRegCallback==\null && \initialized(&settings->readInputRegCallback); */
 /*@ assert default_writeRegCallback: settings->writeRegCallback==\null && \initialized(&settings->writeRegCallback); */
 /*@ assert default_processPduCallback: settings->processPduCallback==\null && \initialized(&settings->processPduCallback); */
 /*@ assert default_tickCallback: settings->tickCallback==\null && \initialized(&settings->tickCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->task.stackSize=0;
 settings->task.priority=0;
 settings->port=0;
 settings->unitId=0;
 settings->timeout=0;
 modbusServerGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->task.stackSize==MODBUS_SERVER_STACK_SIZE && settings->task.priority==MODBUS_SERVER_PRIORITY && settings->netContext==\null && settings->interface==\null && settings->port==MODBUS_TCP_PORT && settings->unitId==MODBUS_DEFAULT_UNIT_ID && settings->timeout==MODBUS_SERVER_TIMEOUT && settings->openCallback==\null && settings->closeCallback==\null && settings->tlsInitCallback==\null && settings->lockCallback==\null && settings->unlockCallback==\null && settings->readCoilCallback==\null && settings->readDiscreteInputCallback==\null && settings->writeCoilCallback==\null && settings->readRegCallback==\null && settings->readHoldingRegCallback==\null && settings->readInputRegCallback==\null && settings->writeRegCallback==\null && settings->processPduCallback==\null && settings->tickCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
