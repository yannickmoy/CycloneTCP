#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(uint16_t)==2,"Reviewed integer layouts");
_Static_assert(ICMP_TYPE_ECHO_REPLY==0 && ICMP_TYPE_TIMESTAMP_REPLY==14 && ICMP_TYPE_ADDR_MASK_REPLY==18 && ICMP_TYPE_ECHO_REQUEST==8 && ICMP_TYPE_TIMESTAMP_REQUEST==13 && ICMP_TYPE_ADDR_MASK_REQUEST==17,"Predicate ICMP values");
/*@ terminates \true; exits \false; assigns \nothing; */
void proofSessionInboundShort(void) {
 NatContext context;NetInterface interfaces[2];NatSession *result;context.publicInterface=&interfaces[0];
 { NatSession table[2];NatIpPacket packet;
 packet.interface=&interfaces[0];context.numSessions=0;
 result=natMatchSession(&context,&packet);
 /*@ assert empty_null: result==\null; */
 /*@ assert empty_pointer_unread: !\initialized(&context.sessions); */
 /*@ assert empty_protocol_unread: !\initialized(&packet.protocol); */
 context.sessions=table;context.numSessions=1;
 table[0].protocol=IPV4_PROTOCOL_TCP;packet.protocol=IPV4_PROTOCOL_UDP;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_protocol_miss: result==\null; */
 /*@ assert inbound_ips_unread: !\initialized(&table[0].remoteIpAddr) && !\initialized(&packet.srcIpAddr); */
 packet.protocol=IPV4_PROTOCOL_TCP;table[0].remoteIpAddr=0;packet.srcIpAddr=1;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_first_ip_miss: result==\null; */
 /*@ assert inbound_second_ip_unread: !\initialized(&table[0].publicIpAddr) && !\initialized(&packet.destIpAddr); */
 table[0].remoteIpAddr=1;table[0].publicIpAddr=0;packet.destIpAddr=1;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_second_ip_miss: result==\null; */
 /*@ assert inbound_ports_unread: !\initialized(&table[0].remotePort) && !\initialized(&packet.srcPort); */
 table[0].publicIpAddr=1;table[0].remotePort=0;packet.srcPort=1;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_first_port_miss: result==\null; */
 /*@ assert inbound_second_port_unread: !\initialized(&table[0].publicPort) && !\initialized(&packet.destPort); */
 table[0].remotePort=1;table[0].publicPort=0;packet.destPort=0;context.numSessions=UINT32_MAX;
 /*@ assert first_matches: proofNatInboundSessionMatch(&table[0],&packet); */
 /*@ assert only_first_reached: \forall integer j; 0 <= j < context.numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(table+k,&packet)) ==> j==0; */
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_prefix_match: result==&table[0]; */
 /*@ assert inbound_suffix_unread: !\initialized(&table[1].protocol) && !\initialized(&table[0].timestamp); */
 context.numSessions=1;table[0].protocol=IPV4_PROTOCOL_ICMP;packet.protocol=IPV4_PROTOCOL_ICMP;table[0].publicIcmpQueryId=0;packet.icmpQueryId=1;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_icmp_id_miss: result==\null; */
 /*@ assert inbound_icmp_type_unread: !\initialized(&packet.icmpType); */
 table[0].publicIcmpQueryId=1;packet.icmpType=Frama_C_interval(0,65535);
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_icmp_type: (packet.icmpType==0 || packet.icmpType==14 || packet.icmpType==18) ? result==&table[0] : result==\null; */
 table[0].protocol=0U;packet.protocol=0U;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_none_miss: result==\null; */
 table[0].protocol=4294967295U;packet.protocol=4294967295U;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_unknown_miss: result==\null; */
 }
 /*@ assert interfaces_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert lock_unread: !\initialized(&context.netContext); */
}
/*@ terminates \true; exits \false; assigns \nothing; */
void proofSessionOutboundShort(void) {
 NatContext context;NetInterface interfaces[2];NatSession *result;context.publicInterface=&interfaces[0];
 { NatSession table[2];NatIpPacket packet;
 packet.interface=&interfaces[1];context.numSessions=0;
 context.sessions=table;context.numSessions=1;
 table[0].privateInterface=&interfaces[0];
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_interface_miss: result==\null; */
 /*@ assert outbound_protocols_unread: !\initialized(&table[0].protocol) && !\initialized(&packet.protocol); */
 table[0].privateInterface=packet.interface;
 table[0].protocol=IPV4_PROTOCOL_TCP;packet.protocol=IPV4_PROTOCOL_UDP;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_protocol_miss: result==\null; */
 /*@ assert outbound_ips_unread: !\initialized(&table[0].privateIpAddr) && !\initialized(&packet.srcIpAddr); */
 packet.protocol=IPV4_PROTOCOL_TCP;table[0].privateIpAddr=0;packet.srcIpAddr=1;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_first_ip_miss: result==\null; */
 /*@ assert outbound_second_ip_unread: !\initialized(&table[0].remoteIpAddr) && !\initialized(&packet.destIpAddr); */
 table[0].privateIpAddr=1;table[0].remoteIpAddr=0;packet.destIpAddr=1;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_second_ip_miss: result==\null; */
 /*@ assert outbound_ports_unread: !\initialized(&table[0].privatePort) && !\initialized(&packet.srcPort); */
 table[0].remoteIpAddr=1;table[0].privatePort=0;packet.srcPort=1;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_first_port_miss: result==\null; */
 /*@ assert outbound_second_port_unread: !\initialized(&table[0].remotePort) && !\initialized(&packet.destPort); */
 table[0].privatePort=1;table[0].remotePort=0;packet.destPort=0;context.numSessions=UINT32_MAX;
 /*@ assert first_matches: proofNatOutboundSessionMatch(&table[0],&packet); */
 /*@ assert only_first_reached: \forall integer j; 0 <= j < context.numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(table+k,&packet)) ==> j==0; */
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_prefix_match: result==&table[0]; */
 /*@ assert outbound_suffix_unread: !\initialized(&table[1].protocol) && !\initialized(&table[0].timestamp); */
 context.numSessions=1;table[0].protocol=IPV4_PROTOCOL_ICMP;packet.protocol=IPV4_PROTOCOL_ICMP;table[0].privateIcmpQueryId=0;packet.icmpQueryId=1;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_icmp_id_miss: result==\null; */
 /*@ assert outbound_icmp_type_unread: !\initialized(&packet.icmpType); */
 table[0].privateIcmpQueryId=1;packet.icmpType=Frama_C_interval(0,65535);
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_icmp_type: (packet.icmpType==8 || packet.icmpType==13 || packet.icmpType==17) ? result==&table[0] : result==\null; */
 table[0].protocol=0U;packet.protocol=0U;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_none_miss: result==\null; */
 table[0].protocol=4294967295U;packet.protocol=4294967295U;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_unknown_miss: result==\null; */
 }
 /*@ assert interfaces_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert lock_unread: !\initialized(&context.netContext); */
}
/*@ terminates \true; exits \false; assigns \nothing; */
void proofSessionInboundSymbolic(void) {
 NatContext context;NetInterface interfaces[2];NatSession *result;context.publicInterface=&interfaces[0];
 { NatSession table[2];NatIpPacket packet;
 Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4Addr src=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),dest=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t srcPort=Frama_C_interval(0,65535),destPort=Frama_C_interval(0,65535),id=Frama_C_interval(0,65535),type=Frama_C_interval(0,65535);
 int first=Frama_C_interval(0,1);
 context.publicInterface=Frama_C_interval(0,1)?NULL:interfaces+2;packet.interface=context.publicInterface;
 packet.protocol=protocol;packet.srcIpAddr=src;packet.destIpAddr=dest;packet.srcPort=srcPort;packet.destPort=destPort;packet.icmpQueryId=id;packet.icmpType=type;context.sessions=table;context.numSessions=2;
 table[0].protocol=protocol;table[0].remoteIpAddr=src;table[0].publicIpAddr=dest;table[0].remotePort=srcPort;table[0].publicPort=first?destPort:(uint16_t)(destPort^1U);table[0].publicIcmpQueryId=first?id:(uint16_t)(id^1U);
 table[1].protocol=protocol;table[1].remoteIpAddr=src;table[1].publicIpAddr=dest;table[1].remotePort=srcPort;table[1].publicPort=destPort;table[1].publicIcmpQueryId=id;
 result=natMatchSession(&context,&packet);
 /*@ assert inbound_first_match: (protocol==IPV4_PROTOCOL_TCP || protocol==IPV4_PROTOCOL_UDP || (protocol==IPV4_PROTOCOL_ICMP && (type==0 || type==14 || type==18))) ? result==(first?&table[0]:&table[1]) : result==\null; */
 /*@ assert inbound_table_frame: table[0].protocol==protocol && table[0].remoteIpAddr==src && table[1].publicPort==destPort && !\initialized(&table[0].timestamp); */
 /*@ assert inbound_input_frame: packet.srcIpAddr==src && packet.destIpAddr==dest && packet.icmpType==type && context.sessions==table && context.numSessions==2; */
 }
 /*@ assert interfaces_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert lock_unread: !\initialized(&context.netContext); */
}
/*@ terminates \true; exits \false; assigns \nothing; */
void proofSessionOutboundSymbolic(void) {
 NatContext context;NetInterface interfaces[2];NatSession *result;context.publicInterface=&interfaces[0];
 { NatSession table[2];NatIpPacket packet;
 Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4Addr src=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),dest=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t srcPort=Frama_C_interval(0,65535),destPort=Frama_C_interval(0,65535),id=Frama_C_interval(0,65535),type=Frama_C_interval(0,65535);
 int first=Frama_C_interval(0,1);
 context.publicInterface=&interfaces[0];packet.interface=Frama_C_interval(0,1)?NULL:interfaces+2;
 packet.protocol=protocol;packet.srcIpAddr=src;packet.destIpAddr=dest;packet.srcPort=srcPort;packet.destPort=destPort;packet.icmpQueryId=id;packet.icmpType=type;context.sessions=table;context.numSessions=2;
 table[0].protocol=protocol;table[0].privateIpAddr=src;table[0].remoteIpAddr=dest;table[0].privatePort=srcPort;table[0].remotePort=first?destPort:(uint16_t)(destPort^1U);table[0].privateIcmpQueryId=first?id:(uint16_t)(id^1U);
 table[0].privateInterface=packet.interface;
 table[1].protocol=protocol;table[1].privateIpAddr=src;table[1].remoteIpAddr=dest;table[1].privatePort=srcPort;table[1].remotePort=destPort;table[1].privateIcmpQueryId=id;
 table[1].privateInterface=packet.interface;
 result=natMatchSession(&context,&packet);
 /*@ assert outbound_first_match: (protocol==IPV4_PROTOCOL_TCP || protocol==IPV4_PROTOCOL_UDP || (protocol==IPV4_PROTOCOL_ICMP && (type==8 || type==13 || type==17))) ? result==(first?&table[0]:&table[1]) : result==\null; */
 /*@ assert outbound_table_frame: table[0].protocol==protocol && table[0].privateIpAddr==src && table[1].remotePort==destPort && !\initialized(&table[0].timestamp); */
 /*@ assert outbound_input_frame: packet.srcIpAddr==src && packet.destIpAddr==dest && packet.icmpType==type && context.sessions==table && context.numSessions==2; */
 }
 /*@ assert interfaces_unread: !\initialized(&interfaces[0].netContext) && !\initialized(&interfaces[1].netContext); */
 /*@ assert lock_unread: !\initialized(&context.netContext); */
}
void proofEvaGeneratedEntry(void) {
 proofSessionInboundShort();
 proofSessionOutboundShort();
 proofSessionInboundSymbolic();
 proofSessionOutboundSymbolic();
}
