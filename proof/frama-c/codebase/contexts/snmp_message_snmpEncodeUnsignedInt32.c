#include "proof/frama-c/helpers/word_byte_initialization.h"
#include "snmp/snmp_agent_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 union { size_t words[3]; uint8_t bytes[3*sizeof(size_t)]; } overlap;
 uint8_t dest[5]; size_t length;
 uint32_t value = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpEncodeUnsignedInt32(value, dest, &length);
 snmpEncodeUnsignedInt32(value, NULL, &length);
 snmpEncodeUnsignedInt32(value, dest, NULL);
 snmpEncodeUnsignedInt32(value, NULL, NULL);
 snmpEncodeUnsignedInt32(value, dest+5, NULL);
 snmpEncodeUnsignedInt32(value, NULL, &length+1);
 size_t offset = Frama_C_interval(0, sizeof(size_t));
 snmpEncodeUnsignedInt32(value, overlap.bytes+offset, &overlap.words[1]);
}
