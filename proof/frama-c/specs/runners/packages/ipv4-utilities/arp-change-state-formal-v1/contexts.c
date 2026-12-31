#include "core/net.h"
#include "ipv4/arp_cache.h"

void sparseEntry(void) {
   ArpCacheEntry e; systemTicks=0; arpChangeState(&e,ARP_STATE_REACHABLE);
   //@ assert state_value: e.state == ARP_STATE_REACHABLE;
   //@ assert time_initialized: \initialized(&e.timestamp);
}
void sameState(void) {
   ArpCacheEntry e; e.state=ARP_STATE_NONE; e.timestamp=42;
   systemTicks=1; arpChangeState(&e,ARP_STATE_NONE);
   //@ assert state_value: e.state == ARP_STATE_NONE;
   //@ assert time_initialized: \initialized(&e.timestamp);
}
void stateNone(void) { ArpCacheEntry e; systemTicks=0; arpChangeState(&e,ARP_STATE_NONE); }
void statePermanent(void) { ArpCacheEntry e; systemTicks=1; arpChangeState(&e,ARP_STATE_PERMANENT); }
void stateUnknown(void) { ArpCacheEntry e; systemTicks=1; arpChangeState(&e,(ArpState)77); }
void clockMax(void) { ArpCacheEntry e; systemTicks=UINT32_MAX; arpChangeState(&e,ARP_STATE_PROBE); }
void inputByValue(void) {
   ArpCacheEntry e; e.state=ARP_STATE_DELAY; systemTicks=19;
   arpChangeState(&e,e.state);
   //@ assert copied_value: e.state == ARP_STATE_DELAY;
}
void reuseEntry(void) {
   ArpCacheEntry e; systemTicks=2; arpChangeState(&e,ARP_STATE_STALE);
   systemTicks=3; arpChangeState(&e,ARP_STATE_INCOMPLETE);
   //@ assert last_state: e.state == ARP_STATE_INCOMPLETE;
}
void helperClockZero(void) {
   systemTicks=0; systime_t value=osGetSystemTime(); (void)value;
   //@ assert returned_value_initialized: \initialized(&value);
}
void helperClockMax(void) {
   systemTicks=UINT32_MAX; systime_t value=osGetSystemTime(); (void)value;
   //@ assert returned_value_initialized: \initialized(&value);
}
void callerAllPermanent(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   systemTicks=5; arpFlushCache(&i);
}
void callerOneNone(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   i.arpCache[0].state=ARP_STATE_NONE; systemTicks=5; arpFlushCache(&i);
   //@ assert state_none: i.arpCache[0].state == ARP_STATE_NONE;
   //@ assert queue_empty: i.arpCache[0].queueSize == 0;
}
void callerOneEmpty(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   i.arpCache[0].state=ARP_STATE_INCOMPLETE; i.arpCache[0].queueSize=0;
   systemTicks=5; arpFlushCache(&i);
   //@ assert state_none: i.arpCache[0].state == ARP_STATE_NONE;
}
/*@ ensures negative_post: \false; */
void falseState(void) { ArpCacheEntry e; systemTicks=0; arpChangeState(&e,ARP_STATE_REACHABLE); }
/*@ ensures negative_post: \false; */
void falseTimestamp(void) { ArpCacheEntry e; e.state=ARP_STATE_NONE; systemTicks=1; arpChangeState(&e,ARP_STATE_NONE); }
/*@ ensures negative_post: \false; */
void falseClock(void) { systemTicks=0; (void)osGetSystemTime(); }
void nullEntry(void) { systemTicks=0; arpChangeState(NULL,ARP_STATE_NONE); }
void tinyEntry(void) { unsigned char bytes[1]; systemTicks=0; arpChangeState((ArpCacheEntry*)bytes,ARP_STATE_NONE); }
void clockValueObservation(void) {
   ArpCacheEntry e; systemTicks=123; arpChangeState(&e,ARP_STATE_NONE);
   // Diagnostic only: this is not a promised relation for volatile clock reads.
   //@ assert unpromised_clock_value: e.timestamp == 123;
}
