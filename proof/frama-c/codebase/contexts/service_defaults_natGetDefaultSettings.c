#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;NatSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 NatSettings *settings=&box.settings;
 /*@ assert unwritten_publicInterface: !\initialized(&settings->publicInterface); */
 /*@ assert unwritten_publicIpAddrIndex: !\initialized(&settings->publicIpAddrIndex); */
 /*@ assert unwritten_numPrivateInterfaces: !\initialized(&settings->numPrivateInterfaces); */
 /*@ assert unwritten_numPortForwardingRules: !\initialized(&settings->numPortForwardingRules); */
 /*@ assert unwritten_portForwardingRules: !\initialized(&settings->portForwardingRules); */
 /*@ assert unwritten_numSessions: !\initialized(&settings->numSessions); */
 /*@ assert unwritten_sessions: !\initialized(&settings->sessions); */
 natGetDefaultSettings(settings);
 /*@ assert default_publicInterface: settings->publicInterface==\null && \initialized(&settings->publicInterface); */
 /*@ assert default_publicIpAddrIndex: settings->publicIpAddrIndex==0 && \initialized(&settings->publicIpAddrIndex); */
 /*@ assert default_numPrivateInterfaces: settings->numPrivateInterfaces==0 && \initialized(&settings->numPrivateInterfaces); */
 /*@ assert default_numPortForwardingRules: settings->numPortForwardingRules==0 && \initialized(&settings->numPortForwardingRules); */
 /*@ assert default_portForwardingRules: settings->portForwardingRules==\null && \initialized(&settings->portForwardingRules); */
 /*@ assert default_numSessions: settings->numSessions==0 && \initialized(&settings->numSessions); */
 /*@ assert default_sessions: settings->sessions==\null && \initialized(&settings->sessions); */
 NetInterface interface;settings->publicInterface=&interface+1;
 settings->publicIpAddrIndex=1;
 settings->numPrivateInterfaces=1;
 settings->numPortForwardingRules=1;
 settings->numSessions=1;
 natGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->publicInterface==\null && settings->publicIpAddrIndex==0 && settings->numPrivateInterfaces==0 && settings->numPortForwardingRules==0 && settings->portForwardingRules==\null && settings->numSessions==0 && settings->sessions==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
 /*@ assert private_interfaces_unwritten: !\initialized(&settings->privateInterfaces[0]); */
}
