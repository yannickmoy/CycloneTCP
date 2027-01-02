#ifdef PROOF_WP
#include "core/net.h"
#include "core/socket.h"
#include "core/socket_misc.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
/*@ terminates \true; assigns \result; exits \false; */
NetContext *netGetDefaultContext(void);
/*@ terminates \true; assigns \nothing; exits \false; */
void socketRegisterEvents(Socket *socket, OsEvent *event, uint_t eventMask);
/*@ terminates \true; assigns \nothing; exits \false; */
void socketUnregisterEvents(Socket *socket);
/*@ terminates \true; assigns \result; exits \false; */
uint_t socketGetEvents(Socket *socket);
/*@ requires \valid(event); terminates \true; assigns \result, *event; exits \false; */
bool_t osCreateEvent(OsEvent *event);
/*@ requires \valid(event); terminates \true; assigns *event; exits \false; */
void osDeleteEvent(OsEvent *event);
/*@ requires \valid(event); terminates \true; assigns \result, *event; exits \false; */
bool_t osWaitForEvent(OsEvent *event, systime_t timeout);
#endif
