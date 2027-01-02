#ifdef PROOF_WP
#include "core/net.h"
#include "encoding/oid.h"
/*@ requires \valid_read(oid1 + (0 .. oidLen1 - 1)) && \valid_read(oid2 + (0 .. oidLen2 - 1)); terminates \true; assigns \result; exits \false; */
int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2, size_t oidLen2);
#endif
