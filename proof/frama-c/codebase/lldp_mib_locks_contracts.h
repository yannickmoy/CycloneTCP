/* Matching declarations after the LLDP MIB global is declared. */
#ifndef PROOF_LLDP_MIB_LOCKS_CONTRACTS_H
#define PROOF_LLDP_MIB_LOCKS_CONTRACTS_H
#include "core/net.h"
#include "mibs/lldp_mib_module.h"
#include "mibs/lldp_mib_impl.h"
/*@
#if defined(_OS_PORT_NONE_H)
   requires \initialized(&lldpMibBase.lldpAgentContext);
   requires \valid_read(lldpMibBase.lldpAgentContext);
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   //Other RTOS backends require their actual mutex effects and termination.
   terminates \false;
   exits \true;
#endif
*/
void lldpMibLock(void);
/*@
#if defined(_OS_PORT_NONE_H)
   requires \initialized(&lldpMibBase.lldpAgentContext);
   requires \valid_read(lldpMibBase.lldpAgentContext);
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   //Other RTOS backends require their actual mutex effects and termination.
   terminates \false;
   exits \true;
#endif
*/
void lldpMibUnlock(void);
#endif
