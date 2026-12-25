/* Proof interface for the pinned no-RTOS clock body with host-OS branches
 * disabled and the default OS_SYSTICKS_TO_MS identity conversion. The actual
 * Common/os_port_none.c body must be verified with this declaration. No claim
 * about asynchronous tick updates, clock accuracy or other OS backends.
 */
#ifndef PROOF_SNMP_BOOT_CLOCK_H
#define PROOF_SNMP_BOOT_CLOCK_H
#include "proof/frama-c/models/common_helpers.h"
#if defined(USE_NO_RTOS) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
#define FRAMAC_SNMP_BOOT_CLOCK 1
/*@ requires \initialized(&systemTicks);
    terminates \true; exits \false;
    assigns \result \from systemTicks;
*/
systime_t osGetSystemTime(void);
#endif
#endif
