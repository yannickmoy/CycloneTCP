#include "dns_sd/dns_sd_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;DnsSdResponderSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 DnsSdResponderSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_numServices: !\initialized(&settings->numServices); */
 /*@ assert unwritten_services: !\initialized(&settings->services); */
 /*@ assert unwritten_numAnnouncements: !\initialized(&settings->numAnnouncements); */
 /*@ assert unwritten_ttl: !\initialized(&settings->ttl); */
 /*@ assert unwritten_stateChangeEvent: !\initialized(&settings->stateChangeEvent); */
 dnsSdResponderGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_numServices: settings->numServices==0 && \initialized(&settings->numServices); */
 /*@ assert default_services: settings->services==\null && \initialized(&settings->services); */
 /*@ assert default_numAnnouncements: settings->numAnnouncements==MDNS_ANNOUNCE_NUM && \initialized(&settings->numAnnouncements); */
 /*@ assert default_ttl: settings->ttl==DNS_SD_DEFAULT_RR_TTL && \initialized(&settings->ttl); */
 /*@ assert default_stateChangeEvent: settings->stateChangeEvent==\null && \initialized(&settings->stateChangeEvent); */
 NetInterface interface;settings->interface=&interface+1;
 settings->numServices=1;
 settings->numAnnouncements=0;
 settings->ttl=0;
 dnsSdResponderGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->numServices==0 && settings->services==\null && settings->numAnnouncements==MDNS_ANNOUNCE_NUM && settings->ttl==DNS_SD_DEFAULT_RR_TTL && settings->stateChangeEvent==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
