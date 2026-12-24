/* SPDX-License-Identifier: CC0-1.0 */
#define main original_main
#include "repro.c"
#undef main
int main(void)
{
   if (choice & 1U) insert(&tables[1]);
   else insert(&tables[0]);
   Frama_C_show_each_reached(reached);
   return 0;
}
