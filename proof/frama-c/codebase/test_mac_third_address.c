/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Extracted packing-expression regression; not a whole-driver certificate. */
#include <stdint.h>
#include <stdio.h>
typedef struct { uint16_t w[3]; } ProofMacWords;
/*@ requires \valid_read(addresses + (0 .. 2));
    requires \initialized(addresses + (0 .. 2));
    assigns \nothing;
    ensures \result == (integer)addresses[2].w[0] + 65536 * addresses[2].w[1];
*/
uint32_t proofThirdMacLow(const ProofMacWords *addresses)
{
#ifdef PROOF_ORIGINAL
   return addresses[2].w[0] | ((uint32_t)addresses[0].w[2] << 16);
#else
   return addresses[2].w[0] | ((uint32_t)addresses[2].w[1] << 16);
#endif
}
int main(void)
{
   const uint16_t lows[] = {0, 1, 0x7fff, 0x8000, 0xfffe, 0xffff};
   ProofMacWords addresses[3] = {0};
   for(uint32_t n = 0; n < 6; n++) {
      for(uint32_t word = 0; word < 65536; word++) {
         addresses[0].w[2] = (uint16_t)(word ^ 0xffff);
         addresses[2].w[0] = lows[n];
         addresses[2].w[1] = (uint16_t)word;
         uint64_t expected = (uint64_t)lows[n] + 65536 * (uint64_t)word;
         uint32_t actual = proofThirdMacLow(addresses);
         if(actual != expected) {
            printf("wrong third address: actual=%08x expected=%08x\n", actual, (uint32_t)expected);
            return 1;
         }
      }
   }
   puts("393216 third-address packing cases checked");
   return 0;
}
