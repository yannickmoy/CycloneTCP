/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Runtime/return-range regression, not a test of generator security. */
#include <assert.h>
#include "core/net_misc.c"

int main(void)
{
   static const uint32_t bounds[][2] = {
      {0, UINT32_MAX}, {1, UINT32_MAX}, {UINT32_MAX - 1, UINT32_MAX},
      {0, 0}, {UINT32_MAX, UINT32_MAX}, {UINT32_MAX, 0},
      {0, 1}, {0, UINT32_MAX - 1}, {0x7FFFFFFFU, 0x80000000U},
      {49152, 65535}, {100, 99}
   };
   static const uint32_t words[] = {0, 1, 0x7FFFFFFFU, 0x80000000U, UINT32_MAX};
   size_t i, j;

   for(i = 0; i < sizeof(bounds) / sizeof(bounds[0]); i++)
   {
      for(j = 0; j < sizeof(words) / sizeof(words[0]); j++)
      {
         NetContext context = {0};
         NetContext reference;
         uint32_t min = bounds[i][0];
         uint32_t max = bounds[i][1];
         uint32_t expected = min;
         uint32_t actual;

         context.entropy = words[j];
         reference = context;
         if(max > min)
         {
            uint32_t value = netGenerateRand(&reference);
            uint64_t span = (uint64_t) max - min + 1;
            expected = min + (uint32_t) ((uint64_t) value % span);
         }
         actual = netGenerateRandRange(&context, min, max);
         assert(actual == expected);
         assert(actual >= min);
         assert(max <= min || actual <= max);
      }
   }
   /* The default-value branch never dereferences context. */
   assert(netGenerateRandRange(NULL, 17, 0) == 17);
   assert(netGenerateRandRange(NULL, 0, 0) == 0);
   return 0;
}
