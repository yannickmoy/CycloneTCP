/* Assumed contracts of the no-RTOS port services (single task; event and mutex objects are plain cells). */
#include "os_port.h"
/*@ requires \valid(event); terminates \true; exits \false; assigns *event \from \nothing; ensures \initialized(event); */
void osSetEvent(OsEvent *event);
/*@ requires \valid(event); terminates \true; exits \false; assigns *event \from \nothing; assigns \result \from indirect:*event; ensures \initialized(event); */
bool_t osSetEventFromIsr(OsEvent *event);
/*@ requires \valid(mutex); terminates \true; exits \false; assigns *mutex \from \nothing; */
void osAcquireMutex(OsMutex *mutex);
/*@ requires \valid(mutex); terminates \true; exits \false; assigns *mutex \from \nothing; */
void osReleaseMutex(OsMutex *mutex);
/*@ terminates \true; exits \false; assigns \result \from \nothing; */
systime_t osGetSystemTime(void);
