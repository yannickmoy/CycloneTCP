#include "mdns/mdns_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(MdnsState)==4 && (MdnsState)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed mDNS scalar layout");
extern void proofStateCallback(MdnsResponderContext *,NetInterface *,MdnsState);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;MdnsResponderSettings settings;uint32_t right;} envelope;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);envelope.left=marker;envelope.right=marker;
 MdnsResponderSettings *settings=&envelope.settings;
 /*@ assert interface_unwritten: !\initialized(&settings->interface); */
 /*@ assert callback_unwritten: !\initialized(&settings->stateChangeEvent); */
 mdnsResponderGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_numAnnouncements: settings->numAnnouncements==MDNS_ANNOUNCE_NUM && \initialized(&settings->numAnnouncements); */
 /*@ assert default_ttl: settings->ttl==MDNS_DEFAULT_RR_TTL && \initialized(&settings->ttl); */
 /*@ assert default_stateChangeEvent: settings->stateChangeEvent==\null && \initialized(&settings->stateChangeEvent); */
 NetInterface interface;settings->interface=&interface+1;settings->stateChangeEvent=proofStateCallback;
 settings->numAnnouncements=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);settings->ttl=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 mdnsResponderGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->stateChangeEvent==\null && settings->numAnnouncements==MDNS_ANNOUNCE_NUM && settings->ttl==MDNS_DEFAULT_RR_TTL; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
