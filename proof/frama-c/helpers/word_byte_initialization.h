#ifndef PROOF_WORD_BYTE_HELPERS_H
#define PROOF_WORD_BYTE_HELPERS_H
#define FRAMAC_WORD_BYTE_PROOFS 1
#include <stdint.h>
/*@ ghost
/@ requires \valid_read(p);
   requires \initialized(p);
   terminates \true; exits \false; assigns \nothing;
   ensures \initialized((const uint8_t *)p + (0 .. 3));
@/
void proofWordBytes32(const uint32_t *p);
*/
#endif
