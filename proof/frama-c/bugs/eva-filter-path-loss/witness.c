/* SPDX-License-Identifier: CC0-1.0 */
#include <stdio.h>
#define main analyzed_main
#include "repro.c"
#undef main

void Frama_C_show_each_reached(int value)
{
   printf("choice=%u reached=%d\n", choice, value);
}

int main(void)
{
   for (unsigned int index = 0; index < 2; index++) {
      for (int i = 0; i < 2; i++)
         for (int j = 0; j < 2; j++) tables[i].slots[j].used = 0;
      reached = 0;
      choice = index;
      if (analyzed_main() != 0 || reached != 1) return 1;
   }
   return 0;
}
