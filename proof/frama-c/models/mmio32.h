/* Explicit per-access MMIO abstraction. Reads may return any uint32_t;
 * writes affect only the addressed mapped word. No peripheral protocol,
 * hardware progress, DMA, ISR, or other-memory side effects are verified.
 */
#ifndef PROOF_MMIO32_H
#define PROOF_MMIO32_H
#include <stdint.h>
#include <__fc_builtin.h>
/* The analysis entropy object is distinct from the mapped device words.
 * This makes the memory-model separation obligation explicit at callers. */
/*@ requires \valid_read(p) && \initialized(p);
    requires \separated(p, &Frama_C_entropy_source); terminates \true; exits \false;
    assigns \result; allocates \nothing; frees \nothing; */
uint32_t proofMmioRead32(volatile uint32_t *p);
/*@ requires \valid(p); terminates \true; exits \false;
    assigns *p; allocates \nothing; frees \nothing; */
uint32_t proofMmioWrite32(volatile uint32_t *p, uint32_t value);
#endif
