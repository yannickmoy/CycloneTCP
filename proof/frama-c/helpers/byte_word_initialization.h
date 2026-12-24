/* Checked ghost proof helpers for the Bytes model; no executable code.
 * Their postconditions must be proved separately before accepting callers. */
#ifndef PROOF_BYTE_WORD_HELPERS_H
#define PROOF_BYTE_WORD_HELPERS_H
#define FRAMAC_BYTE_WORD_PROOFS 1
#include <stdint.h>
/*@ ghost
/@ requires \valid_read(p + (0..3));
   requires \initialized(p) && \initialized(p+1) &&
      \initialized(p+2) && \initialized(p+3);
   terminates \true; exits \false; assigns \nothing;
   ensures \initialized((const uint32_t *)p);
@/
void proofByteWord32(const uint8_t *p);
/@ requires \valid_read(p + (0..1));
   requires \initialized(p) && \initialized(p+1);
   terminates \true; exits \false; assigns \nothing;
   ensures \initialized((const uint16_t *)p);
@/
void proofByteWord16(const uint8_t *p);
*/

#endif
