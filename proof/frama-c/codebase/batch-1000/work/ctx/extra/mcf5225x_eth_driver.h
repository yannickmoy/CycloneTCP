/* Rounding an address up to 16 moves it by 0 to 15 bytes; the linker chooses the buffer address, so any of them is possible. */
static uint8_t *proofAlign16(uint8_t *p) { return p + Frama_C_interval(0, 15); }
#undef FEC_ALIGN16
#define FEC_ALIGN16(p) ((void *) proofAlign16((uint8_t *) (p)))
