#include "core/net.h"
#include "lldp/lldp.h"

/* ASSUMED: what a user send callback may do. It can rewrite the frame, must leave it well formed, and returns. */
/*@ requires \valid(port) && \initialized(&(*lldpdu).length) && (*lldpdu).length<=sizeof((*lldpdu).data) && \initialized((*lldpdu).data+(0..(*lldpdu).length-1));
    terminates \true; exits \false;
    assigns *lldpdu \from *lldpdu, *port;
    ensures \initialized(&(*lldpdu).length) && (*lldpdu).length<=sizeof((*lldpdu).data) && \initialized((*lldpdu).data+(0..(*lldpdu).length-1)); */
extern void lldpSendCallbackModel(LldpPortEntry *port, LldpDataUnit *lldpdu);
