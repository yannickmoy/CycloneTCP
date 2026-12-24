/* Standalone arithmetic regression; not a whole-driver certificate. */
#include <stdint.h>
#include <stdio.h>
/*@ assigns \result \from byte;
    ensures \result == (integer)byte * 16777216;
*/
uint32_t proofPackMacHighByte(uint8_t byte)
{
#ifdef PROOF_ORIGINAL
   return byte << 24;
#else
   return (uint32_t)byte << 24;
#endif
}
#ifndef __FRAMAC__
int main(void)
{
   unsigned int i;
   for(i = 0; i <= UINT8_MAX; i++)
   {
      uint64_t expected = (uint64_t)i * UINT64_C(16777216);
      if(proofPackMacHighByte((uint8_t)i) != expected)
         return 1;
   }
   puts("256 MAC-byte values passed against a 64-bit multiplication reference");
   return 0;
}
#endif
