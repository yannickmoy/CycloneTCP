#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;
 LldpNeighborEntry entries[3];
 context.numNeighbors = 0;
 LldpNeighborEntry *selected = lldpCreateNeighborEntry(&context);
 /*@ assert zero_unwritten_pointer: selected == \null; */
 context.neighbors = NULL;
 selected = lldpCreateNeighborEntry(&context);
 /*@ assert zero_null_pointer: selected == \null; */
 context.neighbors = entries + 3;
 selected = lldpCreateNeighborEntry(&context);
 /*@ assert zero_one_past: selected == \null; */
 context.neighbors = entries;
 context.numNeighbors = 3;
 entries[0].rxInfo.length = Frama_C_size_t_interval(0, SIZE_MAX);
 entries[1].rxInfo.length = Frama_C_size_t_interval(0, SIZE_MAX);
 entries[2].rxInfo.length = Frama_C_size_t_interval(0, SIZE_MAX);
 lldpCreateNeighborEntry(&context);
 entries[0].rxInfo.length = 1;
 entries[1].rxInfo.length = SIZE_MAX;
 entries[2].rxInfo.length = 1;
 selected = lldpCreateNeighborEntry(&context);
 /*@ assert full: selected == \null; */
 entries[2].rxInfo.length = 0;
 selected = lldpCreateNeighborEntry(&context);
 /*@ assert last_slot: selected == &entries[2]; */
 entries[0].rxInfo.length = 0;
 selected = lldpCreateNeighborEntry(&context);
 /*@ assert first_slot: selected == &entries[0]; */
 /*@ assert untouched_payload: !\initialized(&entries[0].rxInfo.data[0]); */
 /*@ assert untouched_ttl: !\initialized(&entries[0].rxInfoTTL); */
 /*@ assert untouched_context: !\initialized(&context.numPorts); */
}
