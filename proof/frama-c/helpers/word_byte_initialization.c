#include "word_byte_initialization.h"
/*@ ghost
void proofWordBytes32(const uint32_t *p) {
 /@ assert byte_0: \initialized((const uint8_t *)p + 0); @/
 /@ assert byte_1: \initialized((const uint8_t *)p + 1); @/
 /@ assert byte_2: \initialized((const uint8_t *)p + 2); @/
 /@ assert byte_3: \initialized((const uint8_t *)p + 3); @/
}
*/
