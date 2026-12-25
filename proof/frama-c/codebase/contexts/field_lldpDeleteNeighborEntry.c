#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 LldpNeighborEntry entry;
 lldpDeleteNeighborEntry(&entry);
 /*@ assert cleared: entry.rxInfoTTL == 0 && entry.rxInfo.length == 0 && entry.portIndex == 0; */
 /*@ assert unwritten_index: !\initialized(&entry.index); */
 /*@ assert unwritten_timestamp: !\initialized(&entry.timeMark); */
 entry.rxInfoTTL = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 entry.portIndex = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 entry.rxInfo.length = Frama_C_size_t_interval(0, SIZE_MAX);
 entry.index = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 entry.timeMark = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 uint32_t savedIndex = entry.index;
 uint32_t savedTime = entry.timeMark;
 lldpDeleteNeighborEntry(&entry);
 /*@ assert cleared_again: entry.rxInfoTTL == 0 && entry.rxInfo.length == 0 && entry.portIndex == 0; */
 /*@ assert preserved_index: entry.index == savedIndex; */
 /*@ assert preserved_timestamp: entry.timeMark == savedTime; */
}
