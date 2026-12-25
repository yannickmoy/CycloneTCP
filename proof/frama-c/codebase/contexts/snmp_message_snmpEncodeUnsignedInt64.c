#include "snmp/snmp_agent_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 union { size_t words[3]; uint8_t bytes[3*sizeof(size_t)]; } overlap;
 uint8_t dest[9]; size_t length;
 uint64_t value = Frama_C_unsigned_long_long_interval(0, UINT64_MAX);
 snmpEncodeUnsignedInt64(value, dest, &length);
 snmpEncodeUnsignedInt64(value, NULL, &length);
 snmpEncodeUnsignedInt64(value, dest, NULL);
 snmpEncodeUnsignedInt64(value, NULL, NULL);
 snmpEncodeUnsignedInt64(value, dest+9, NULL);
 snmpEncodeUnsignedInt64(value, NULL, &length+1);
 size_t offset = Frama_C_interval(0, sizeof(size_t));
 snmpEncodeUnsignedInt64(value, overlap.bytes+offset, &overlap.words[1]);
}
