/* SPDX-License-Identifier: CC0-1.0 */
/* Standalone reduction: all slots start free, so insertion always succeeds. */
volatile unsigned int choice;
extern void Frama_C_show_each_reached(int);
struct Slot { int used; };
struct Table { struct Slot slots[2]; };
struct Table tables[2];
int reached;
void insert(struct Table *table) {
  struct Slot *first = 0;
  for (int i = 0; i < 2; i++) {
    struct Slot *entry = &table->slots[i];
    if (entry->used == 0 && first == 0) first = entry;
  }
  if (first != 0) {
    reached = 1;
    first->used = 1;
  }
}
int main(void) {
  insert(&tables[(choice & 1U)]);
  Frama_C_show_each_reached(reached);
  return 0;
}
