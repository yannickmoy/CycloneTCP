#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(uint16_t)==2,"Reviewed integer layouts");
void proofEvaGeneratedEntry(void) {
 NatContext context;NatIpPacket packet;NatPortForwardingRule rules[2];NetInterface interfaces[2];NatPortForwardingRule *result;
 context.publicInterface=&interfaces[0];context.numPortForwardingRules=0;packet.interface=&interfaces[0];
 result=natMatchPortForwardingRule(&context,&packet);
 /*@ assert empty_null: result==\null; */
 /*@ assert empty_pointer_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert empty_protocol_unread: !\initialized(&packet.protocol); */
 context.portForwardingRules=rules;context.numPortForwardingRules=1;rules[0].protocol=0;packet.protocol=1;
 result=natMatchPortForwardingRule(&context,&packet);
 /*@ assert inbound_protocol_miss: result==\null; */
 /*@ assert inbound_ports_unread: !\initialized(&packet.destPort) && !\initialized(&rules[0].publicPortMin); */
 packet.protocol=0;packet.destPort=0;rules[0].publicPortMin=1;
 result=natMatchPortForwardingRule(&context,&packet);
 /*@ assert inbound_lower_miss: result==\null; */
 /*@ assert inbound_max_unread: !\initialized(&rules[0].publicPortMax); */
 rules[0].publicPortMin=0;rules[0].publicPortMax=0;context.numPortForwardingRules=UINT32_MAX;
 result=natMatchPortForwardingRule(&context,&packet);
 /*@ assert cleared_protocol_matches: result==&rules[0]; */
 /*@ assert suffix_unread: !\initialized(&rules[1].protocol) && !\initialized(&rules[0].privateInterface); */
 {
 NatIpPacket outgoing;NatPortForwardingRule rule;
 outgoing.interface=&interfaces[1];context.portForwardingRules=&rule;context.numPortForwardingRules=1;rule.privateInterface=&interfaces[0];
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_interface_miss: result==\null; */
 /*@ assert outbound_protocols_unread: !\initialized(&rule.protocol) && !\initialized(&outgoing.protocol); */
 rule.privateInterface=outgoing.interface;rule.protocol=0;outgoing.protocol=1;
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_protocol_miss: result==\null; */
 /*@ assert outbound_ips_unread: !\initialized(&rule.privateIpAddr) && !\initialized(&outgoing.srcIpAddr); */
 rule.protocol=1;rule.privateIpAddr=0;outgoing.srcIpAddr=1;
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_ip_miss: result==\null; */
 /*@ assert outbound_ports_unread: !\initialized(&rule.privatePortMin) && !\initialized(&outgoing.srcPort); */
 rule.privateIpAddr=1;rule.privatePortMin=1;outgoing.srcPort=0;
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_lower_miss: result==\null; */
 /*@ assert outbound_max_unread: !\initialized(&rule.privatePortMax); */
 rule.privatePortMin=0;rule.privatePortMax=0;context.numPortForwardingRules=UINT32_MAX;
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_prefix_match: result==&rule; */
 /*@ assert outbound_public_unread: !\initialized(&rule.publicPortMin) && !\initialized(&rule.publicPortMax); */
 }
 {
 NatPortForwardingRule table[2];NatIpPacket incoming;
 Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t port=Frama_C_interval(0,65535),lo=Frama_C_interval(0,65535),hi=Frama_C_interval(0,65535);
 context.publicInterface=Frama_C_interval(0,1)?NULL:interfaces+2;incoming.interface=context.publicInterface;incoming.protocol=protocol;incoming.destPort=port;context.portForwardingRules=table;context.numPortForwardingRules=2;
 table[0].protocol=protocol;table[0].publicPortMin=lo;table[0].publicPortMax=hi;
 table[1].protocol=protocol;table[1].publicPortMin=0;table[1].publicPortMax=65535;
 result=natMatchPortForwardingRule(&context,&incoming);
 /*@ assert inbound_first_match: (lo<=port && port<=hi) ? result==&table[0] : result==&table[1]; */
 /*@ assert inbound_rule_frames: table[0].protocol==protocol && table[0].publicPortMin==lo && table[0].publicPortMax==hi; */
 /*@ assert inbound_input_frames: incoming.destPort==port && context.portForwardingRules==table && context.numPortForwardingRules==2; */
 }
 {
 NatPortForwardingRule table[2];NatIpPacket outgoing;
 Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);Ipv4Addr addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t port=Frama_C_interval(0,65535),lo=Frama_C_interval(0,65535),hi=Frama_C_interval(0,65535);
 context.publicInterface=&interfaces[0];outgoing.interface=Frama_C_interval(0,1)?NULL:interfaces+2;outgoing.protocol=protocol;outgoing.srcIpAddr=addr;outgoing.srcPort=port;context.portForwardingRules=table;context.numPortForwardingRules=2;
 table[0].privateInterface=outgoing.interface;table[0].protocol=protocol;table[0].privateIpAddr=addr;table[0].privatePortMin=lo;table[0].privatePortMax=hi;
 table[1].privateInterface=outgoing.interface;table[1].protocol=protocol;table[1].privateIpAddr=addr;table[1].privatePortMin=0;table[1].privatePortMax=65535;
 result=natMatchPortForwardingRule(&context,&outgoing);
 /*@ assert outbound_first_match: (lo<=port && port<=hi) ? result==&table[0] : result==&table[1]; */
 /*@ assert outbound_rule_frames: table[0].protocol==protocol && table[0].privateIpAddr==addr && table[0].privatePortMin==lo && table[0].privatePortMax==hi; */
 /*@ assert outbound_input_frames: outgoing.srcPort==port && outgoing.srcIpAddr==addr && context.numPortForwardingRules==2; */
 }
 /*@ assert interfaces_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert lock_unread: !\initialized(&context.netContext); */
}
