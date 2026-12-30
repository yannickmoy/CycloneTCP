#include "core/net.h"
#include "core/net_misc.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

extern volatile systime_t systemTicks;
extern void __real_netLock(NetContext *context);
extern void __real_netUnlock(NetContext *context);
extern systime_t __real_osGetSystemTime(void);
static int events[16], eventCount, callbackMode;
static NetContext net1, net2;
static DnsSdResponderContext context1, context2;
static NetContext *unlockArg, *lockArg;
static systime_t lastSample, requestedDelay;
static MdnsState requestedState;
static unsigned callbacks;
static void record(int event) { assert(eventCount < 16); events[eventCount++] = event; }
void __wrap_netLock(NetContext *context) { lockArg = context; record(40); __real_netLock(context); }
void __wrap_netUnlock(NetContext *context) { unlockArg = context; record(20); __real_netUnlock(context); }
systime_t __wrap_osGetSystemTime(void) { lastSample = __real_osGetSystemTime(); record(10); return lastSample; }
void __wrap_dnsSdResponderChangeInstanceName(DnsSdResponderService *service)
{ (void) service; fputs("EXCLUDED_CHANGE_NAME\n", stderr); abort(); }
error_t __wrap_dnsSdResponderSendProbe(DnsSdResponderService *service)
{ (void) service; fputs("EXCLUDED_PROBE\n", stderr); abort(); }
error_t __wrap_dnsSdResponderSendAnnouncement(DnsSdResponderService *service)
{ (void) service; fputs("EXCLUDED_ANNOUNCEMENT\n", stderr); abort(); }
uint32_t __wrap_netGenerateRandRange(NetContext *context, uint32_t min, uint32_t max)
{ (void) context; (void) min; (void) max; fputs("EXCLUDED_RANDOM_CALL\n", stderr); abort(); }
#define MATCH(A, B) _Static_assert(__builtin_types_compatible_p(__typeof__(&(A)), __typeof__(&(B))), "type mismatch " #A)
MATCH(netLock, __real_netLock); MATCH(netLock, __wrap_netLock);
MATCH(netUnlock, __real_netUnlock); MATCH(netUnlock, __wrap_netUnlock);
MATCH(osGetSystemTime, __real_osGetSystemTime); MATCH(osGetSystemTime, __wrap_osGetSystemTime);
MATCH(dnsSdResponderChangeInstanceName, __wrap_dnsSdResponderChangeInstanceName);
MATCH(dnsSdResponderSendProbe, __wrap_dnsSdResponderSendProbe);
MATCH(dnsSdResponderSendAnnouncement, __wrap_dnsSdResponderSendAnnouncement);
MATCH(netGenerateRandRange, __wrap_netGenerateRandRange);

static void callback(DnsSdResponderService *service, NetInterface *interface, MdnsState state)
{
   assert(interface == NULL);
   assert(state == requestedState);
   assert(service->state == state);
   assert(service->timeout == requestedDelay);
   assert(service->retransmitCount == 0);
   assert(service->timestamp == lastSample);
   record(30); callbacks++;
   if(callbackMode == 2) { service->state = MDNS_STATE_INIT; service->timeout = 42; service->retransmitCount = 9; }
   if(callbackMode == 3) { context1.netContext = &net2; service->context = &context2; systemTicks = 0xeeee; }
   if(callbackMode == 4) { free(service); }
   if(callbackMode == 5) { free(service->context); }
   if(callbackMode == 6) { context1.netContext = NULL; }
}
static void setup(int cb, MdnsState state, systime_t delay)
{
   /* Poison is finite initialized byte storage, not Eva-uninitialized data. */
   memset(&context1, 0xa5, sizeof(context1));
   memset(&context2, 0x5a, sizeof(context2));
   context1.stateChangeEvent = cb ? callback : NULL;
   context1.netContext = &net1;
   context1.interface = NULL;
   context2.netContext = &net2;
   eventCount = 0; callbacks = 0; unlockArg = NULL; lockArg = NULL;
   systemTicks = 123; callbackMode = cb; requestedState = state; requestedDelay = delay;
}
static void serviceSetup(DnsSdResponderService *service)
{ memset(service, 0xa5, sizeof(*service)); service->context = &context1; }
static void checkOrder(int cb, int tick)
{
   int index = 0;
   if(tick) assert(events[index++] == 10);
   assert(events[index++] == 10);
   if(cb) { assert(events[index++] == 20); assert(events[index++] == 30); assert(events[index++] == 40); }
   assert(eventCount == index);
}
static void positives(void)
{
   const MdnsState states[] = { MDNS_STATE_INIT, MDNS_STATE_PROBING, MDNS_STATE_ANNOUNCING, MDNS_STATE_IDLE };
   const systime_t delays[] = { 0, UINT32_MAX };
   unsigned count = 0;
   for(size_t i = 0; i < 4; i++) for(size_t j = 0; j < 2; j++) for(int cb = 0; cb < 4; cb++)
   {
      DnsSdResponderService service;
      setup(cb, states[i], delays[j]); serviceSetup(&service);
      dnsSdResponderChangeState(&service, states[i], delays[j]);
      checkOrder(cb, 0); assert(service.timestamp == lastSample);
      assert(service.state == (cb == 2 ? MDNS_STATE_INIT : states[i]));
      assert(service.timeout == (cb == 2 ? 42 : delays[j]));
      assert(service.retransmitCount == (cb == 2 ? 9U : 0U));
      assert(callbacks == (unsigned)(cb != 0));
      if(cb) { assert(unlockArg == &net1); assert(lockArg == (cb == 3 ? &net2 : &net1)); }
      if(cb == 3) { assert(service.context == &context2); assert(systemTicks == 0xeeee); }
      count++;
   }
   {
      static const DnsSdResponderContext readOnly = { .stateChangeEvent = NULL };
      DnsSdResponderService service;
      setup(0, MDNS_STATE_IDLE, 13); serviceSetup(&service); service.context = (DnsSdResponderContext *)(void *)&readOnly;
      dnsSdResponderChangeState(&service, MDNS_STATE_IDLE, 13); checkOrder(0, 0); assert(service.timeout == 13); count++;
   }
   {
      setup(4, MDNS_STATE_IDLE, 19);
      DnsSdResponderService *service = malloc(sizeof(*service)); assert(service != NULL); serviceSetup(service);
      dnsSdResponderChangeState(service, MDNS_STATE_IDLE, 19);
      /* Do not read the dangling service pointer or object after callback free. */
      checkOrder(4, 0); assert(callbacks == 1 && lockArg == &net1); count++;
   }
   {
      DnsSdResponderService service;
      setup(2, MDNS_STATE_PROBING, MDNS_PROBE_DEFER_DELAY); serviceSetup(&service);
      context1.numServices = 1; context1.services = &service;
      service.instanceName[0] = 'x'; service.serviceName[0] = 'y';
      service.state = MDNS_STATE_PROBING; service.conflict = FALSE; service.tieBreakLost = TRUE; service.retransmitCount = 1;
      dnsSdResponderTick(&context1); checkOrder(2, 1); assert(callbacks == 1);
      assert(service.state == MDNS_STATE_INIT && service.timeout == 42 && service.retransmitCount == 9); count++;
   }
   printf("POSITIVE %u; MATRIX 32; READONLY 1; SERVICE_FREE 1; TICK_TIE_BREAK 1\n", count);
}
int main(int argc, char **argv)
{
   int mode = argc > 1 ? atoi(argv[1]) : 0;
   if(mode == 0) { positives(); return 0; }
   DnsSdResponderService service;
   setup(1, MDNS_STATE_PROBING, 17); serviceSetup(&service);
   if(mode == 1) dnsSdResponderChangeState(NULL, MDNS_STATE_PROBING, 17);
   if(mode == 2) { void *small = malloc(1); assert(small != NULL); dnsSdResponderChangeState(small, MDNS_STATE_PROBING, 17); }
   if(mode == 3) { static const DnsSdResponderService readOnly = { .context = &context1 }; dnsSdResponderChangeState((DnsSdResponderService *)(void *)&readOnly, MDNS_STATE_PROBING, 17); }
   if(mode == 4) { service.context = NULL; dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17); }
   if(mode == 5) { DnsSdResponderContext *heap = malloc(sizeof(*heap)); assert(heap != NULL); *heap = context1; service.context = heap; callbackMode = 5; dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17); }
   if(mode == 6) { callbackMode = 2; dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17); assert(service.state == MDNS_STATE_PROBING); }
   if(mode == 7) __wrap_dnsSdResponderSendProbe(&service);
   if(mode == 8) { context1.numServices = 1; context1.services = &service; service.instanceName[0] = 'x'; service.serviceName[0] = 'y'; service.state = MDNS_STATE_PROBING; service.conflict = FALSE; service.tieBreakLost = FALSE; service.retransmitCount = 0; service.timestamp = 0; service.timeout = 0; dnsSdResponderTick(&context1); }
   if(mode == 9) __wrap_dnsSdResponderSendAnnouncement(&service);
   if(mode == 10) __wrap_dnsSdResponderChangeInstanceName(&service);
   if(mode == 11) __wrap_netGenerateRandRange(&net1, 0, 1);
   if(mode == 12) { context1.netContext = NULL; dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17); }
   if(mode == 13) { callbackMode = 6; dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17); }
   fputs("CONTROL_RETURNED\n", stderr); return 99;
}
