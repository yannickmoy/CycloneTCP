/* Contract for the actual empty no-RTOS event-deletion body only. */
#ifndef PROOF_EVENT_DEINIT_HELPERS_H
#define PROOF_EVENT_DEINIT_HELPERS_H
#include "os_port.h"
#if defined(_OS_PORT_NONE_H)
/*@ terminates \true; exits \false; assigns \nothing; */
void osDeleteEvent(OsEvent *event);
#endif
#endif
