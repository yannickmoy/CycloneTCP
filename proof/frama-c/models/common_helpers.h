/* Proof declarations for the actual, pinned Common implementations.
 * Include Common/cpu_endian.c and Common/os_port_none.c when using these
 * contracts. This header does not model an arbitrary RTOS implementation.
 */
#ifndef PROOF_COMMON_HELPERS_H
#define PROOF_COMMON_HELPERS_H
#include "os_port.h"
#include "cpu_endian.h"

/*@ terminates \true;
    exits \false;
    assigns \result \from value;
*/
uint16_t swapInt16(uint16_t value);

/*@ terminates \true;
    exits \false;
    assigns \result \from value;
*/
uint32_t swapInt32(uint32_t value);

#if defined(USE_NO_RTOS)
/*@ requires \valid(event);
    terminates \true;
    exits \false;
    assigns *event \from indirect:event;
    ensures *event == TRUE;
    ensures \initialized(event);
*/
void osSetEvent(OsEvent *event);

/*@ terminates \true; exits \false; assigns \nothing; */
void osSuspendAllTasks(void);
/*@ terminates \true; exits \false; assigns \nothing; */
void osResumeAllTasks(void);
/*@ terminates \true; exits \false; assigns \nothing; */
void osAcquireMutex(OsMutex *mutex);
/*@ terminates \true; exits \false; assigns \nothing; */
void osReleaseMutex(OsMutex *mutex);
#endif
#endif
