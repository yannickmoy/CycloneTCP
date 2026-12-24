#include "proof/frama-c/models/common_helpers.h"

/* No-RTOS leaf validation. Scalar inputs cover their complete types. */
void proofCommonHelpersEntry(uint16_t a, uint32_t b)
{
   OsEvent event;
   OsMutex mutex;
   osSetEvent(&event);
   swapInt16(a);
   swapInt32(b);
   osAcquireMutex(&mutex);
   osReleaseMutex(&mutex);
   osSuspendAllTasks();
   osResumeAllTasks();
}
