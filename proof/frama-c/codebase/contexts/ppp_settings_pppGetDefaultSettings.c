#include "ppp/ppp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed PPP scalar layout");
extern error_t proofRand(uint8_t *,size_t);
extern bool_t proofAuth(NetInterface *,const char_t *);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;PppSettings settings;uint32_t right;} envelope;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);envelope.left=marker;envelope.right=marker;
 PppSettings *settings=&envelope.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_mru: !\initialized(&settings->mru); */
 /*@ assert unwritten_accm: !\initialized(&settings->accm); */
 /*@ assert unwritten_authProtocol: !\initialized(&settings->authProtocol); */
 /*@ assert unwritten_randCallback: !\initialized(&settings->randCallback); */
 /*@ assert unwritten_authCallback: !\initialized(&settings->authCallback); */
 pppGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_mru: settings->mru==PPP_DEFAULT_MRU && \initialized(&settings->mru); */
 /*@ assert default_accm: settings->accm==PPP_DEFAULT_ACCM && \initialized(&settings->accm); */
 /*@ assert default_authProtocol: settings->authProtocol==(PPP_AUTH_PROTOCOL_PAP | PPP_AUTH_PROTOCOL_CHAP_MD5) && \initialized(&settings->authProtocol); */
 /*@ assert default_randCallback: settings->randCallback==\null && \initialized(&settings->randCallback); */
 /*@ assert default_authCallback: settings->authCallback==\null && \initialized(&settings->authCallback); */
 NetInterface interface;settings->interface=&interface+1;settings->randCallback=proofRand;settings->authCallback=proofAuth;
 settings->mru=Frama_C_interval(0,UINT16_MAX);settings->accm=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);settings->authProtocol=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 pppGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->mru==PPP_DEFAULT_MRU && settings->accm==PPP_DEFAULT_ACCM && settings->authProtocol==(PPP_AUTH_PROTOCOL_PAP | PPP_AUTH_PROTOCOL_CHAP_MD5) && settings->randCallback==\null && settings->authCallback==\null; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
