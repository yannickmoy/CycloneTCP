#include "snmp/snmp_agent_message.c"
void proofEvaGeneratedEntry(void) {
   SnmpMessage message;
   snmpInitMessage(&message);
   /*@ assert untouched_payload: !\initialized(&message.buffer[0]); */
   /*@ assert untouched_input_length: !\initialized(&message.bufferLen); */
}
