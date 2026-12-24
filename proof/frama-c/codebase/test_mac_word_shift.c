/* SPDX-License-Identifier: GPL-2.0-or-later */
#include <stdint.h>
#include <stdio.h>
/*@ assigns \nothing;
    ensures \result == (integer)word * 65536;
*/
uint32_t proofPackMacHighWord(uint16_t word)
{
#ifdef PROOF_ORIGINAL
   return word << 16;
#else
   return (uint32_t)word << 16;
#endif
}
int main(void)
{
   for(uint32_t word = 0; word < 65536; word++) {
      uint32_t packed = proofPackMacHighWord((uint16_t)word);
      uint64_t expected = (uint64_t)word * 65536;
      if(packed != expected) return 1;
   }
   puts("65536 MAC-word values checked");
   return 0;
}
