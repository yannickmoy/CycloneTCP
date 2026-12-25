#include "proof/frama-c/helpers/word_byte_initialization.h"
#include "snmp/snmp_agent_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 union { size_t words[3]; uint8_t bytes[3*sizeof(size_t)]; } overlap;
 uint8_t dest[4]; size_t length;
 int32_t value = Frama_C_interval(INT32_MIN, INT32_MAX);
 snmpEncodeInt32(value, dest, &length);
 snmpEncodeInt32(value, NULL, &length);
 snmpEncodeInt32(value, dest, NULL);
 snmpEncodeInt32(value, NULL, NULL);
 snmpEncodeInt32(value, dest+4, NULL);
 snmpEncodeInt32(value, NULL, &length+1);
 size_t offset = Frama_C_interval(0, sizeof(size_t));
 snmpEncodeInt32(value, overlap.bytes+offset, &overlap.words[1]);
}
