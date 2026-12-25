#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && sizeof(uint16_t)==2,"Reviewed scalar layout");
void proofEvaGeneratedEntry(void) {
 NatContext context;NetContext net;NetInterface iface;
 NetInterface *privateInterface=Frama_C_interval(0,1)?&iface:&iface+1;
 uint_t index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t lo=Frama_C_interval(0,UINT16_MAX),hi=Frama_C_interval(0,UINT16_MAX),dest=Frama_C_interval(0,UINT16_MAX);
 Ipv4Addr ip=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=natSetPortRangeForwardingRule(NULL,index,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert null_error: error==ERROR_INVALID_PARAMETER; */
 error=natSetPortRangeForwardingRule(&context+1,index,IPV4_PROTOCOL_TCP,lo,hi,NULL,ip,dest);
 /*@ assert onepast_unused: error==ERROR_INVALID_PARAMETER; */
 error=natSetPortRangeForwardingRule(&context,index,IPV4_PROTOCOL_TCP,lo,hi,NULL,ip,dest);
 /*@ assert missing_interface: error==ERROR_INVALID_PARAMETER; */
 /*@ assert count_unread: !\initialized(&context.numPortForwardingRules); */
 context.numPortForwardingRules=0;
 error=natSetPortRangeForwardingRule(&context,index,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert empty_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert empty_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert empty_net_unread: !\initialized(&context.netContext); */
 context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error=natSetPortRangeForwardingRule(&context,UINT32_MAX,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert full_count_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert full_count_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert full_count_net_unread: !\initialized(&context.netContext); */
 context.numPortForwardingRules=4;
 error=natSetPortRangeForwardingRule(&context,Frama_C_unsigned_long_long_interval(4,UINT32_MAX),IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert four_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert four_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert four_net_unread: !\initialized(&context.netContext); */
 context.numPortForwardingRules=1;
 {Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(0,5);
 error=natSetPortRangeForwardingRule(&context,0,protocol,lo,hi,privateInterface,ip,dest);
 /*@ assert low_protocol_error: error==ERROR_INVALID_PROTOCOL; */
 /*@ assert low_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert low_net_unread: !\initialized(&context.netContext); */
 }
 {Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(7,16);
 error=natSetPortRangeForwardingRule(&context,0,protocol,lo,hi,privateInterface,ip,dest);
 /*@ assert middle_protocol_error: error==ERROR_INVALID_PROTOCOL; */
 /*@ assert middle_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert middle_net_unread: !\initialized(&context.netContext); */
 }
 {Ipv4Protocol protocol=Frama_C_unsigned_long_long_interval(18,UINT32_MAX);
 error=natSetPortRangeForwardingRule(&context,0,protocol,lo,hi,privateInterface,ip,dest);
 /*@ assert high_protocol_error: error==ERROR_INVALID_PROTOCOL; */
 /*@ assert high_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert high_net_unread: !\initialized(&context.netContext); */
 }
 context.netContext=&net;
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,0,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert tcp0_ok: error==NO_ERROR; */
 /*@ assert tcp0_protocol: rules[0].protocol==IPV4_PROTOCOL_TCP; */
 /*@ assert tcp0_publicPortMin: rules[0].publicPortMin==lo; */
 /*@ assert tcp0_publicPortMax: rules[0].publicPortMax==hi; */
 /*@ assert tcp0_privateInterface: rules[0].privateInterface==privateInterface; */
 /*@ assert tcp0_privateIpAddr: rules[0].privateIpAddr==ip; */
 /*@ assert tcp0_privatePortMin: rules[0].privatePortMin==dest; */
 /*@ assert tcp0_privatePortMax: rules[0].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert tcp0_initialized: \initialized(&rules[0].protocol) && \initialized(&rules[0].publicPortMin) && \initialized(&rules[0].publicPortMax) && \initialized(&rules[0].privateInterface) && \initialized(&rules[0].privateIpAddr) && \initialized(&rules[0].privatePortMin) && \initialized(&rules[0].privatePortMax); */
 /*@ assert tcp0_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert tcp0_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert tcp0_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert tcp0_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(2,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,1,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert tcp1_ok: error==NO_ERROR; */
 /*@ assert tcp1_protocol: rules[1].protocol==IPV4_PROTOCOL_TCP; */
 /*@ assert tcp1_publicPortMin: rules[1].publicPortMin==lo; */
 /*@ assert tcp1_publicPortMax: rules[1].publicPortMax==hi; */
 /*@ assert tcp1_privateInterface: rules[1].privateInterface==privateInterface; */
 /*@ assert tcp1_privateIpAddr: rules[1].privateIpAddr==ip; */
 /*@ assert tcp1_privatePortMin: rules[1].privatePortMin==dest; */
 /*@ assert tcp1_privatePortMax: rules[1].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert tcp1_initialized: \initialized(&rules[1].protocol) && \initialized(&rules[1].publicPortMin) && \initialized(&rules[1].publicPortMax) && \initialized(&rules[1].privateInterface) && \initialized(&rules[1].privateIpAddr) && \initialized(&rules[1].privatePortMin) && \initialized(&rules[1].privatePortMax); */
 /*@ assert tcp1_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert tcp1_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert tcp1_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert tcp1_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(3,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,2,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert tcp2_ok: error==NO_ERROR; */
 /*@ assert tcp2_protocol: rules[2].protocol==IPV4_PROTOCOL_TCP; */
 /*@ assert tcp2_publicPortMin: rules[2].publicPortMin==lo; */
 /*@ assert tcp2_publicPortMax: rules[2].publicPortMax==hi; */
 /*@ assert tcp2_privateInterface: rules[2].privateInterface==privateInterface; */
 /*@ assert tcp2_privateIpAddr: rules[2].privateIpAddr==ip; */
 /*@ assert tcp2_privatePortMin: rules[2].privatePortMin==dest; */
 /*@ assert tcp2_privatePortMax: rules[2].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert tcp2_initialized: \initialized(&rules[2].protocol) && \initialized(&rules[2].publicPortMin) && \initialized(&rules[2].publicPortMax) && \initialized(&rules[2].privateInterface) && \initialized(&rules[2].privateIpAddr) && \initialized(&rules[2].privatePortMin) && \initialized(&rules[2].privatePortMax); */
 /*@ assert tcp2_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert tcp2_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert tcp2_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert tcp2_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(4,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,3,IPV4_PROTOCOL_TCP,lo,hi,privateInterface,ip,dest);
 /*@ assert tcp3_ok: error==NO_ERROR; */
 /*@ assert tcp3_protocol: rules[3].protocol==IPV4_PROTOCOL_TCP; */
 /*@ assert tcp3_publicPortMin: rules[3].publicPortMin==lo; */
 /*@ assert tcp3_publicPortMax: rules[3].publicPortMax==hi; */
 /*@ assert tcp3_privateInterface: rules[3].privateInterface==privateInterface; */
 /*@ assert tcp3_privateIpAddr: rules[3].privateIpAddr==ip; */
 /*@ assert tcp3_privatePortMin: rules[3].privatePortMin==dest; */
 /*@ assert tcp3_privatePortMax: rules[3].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert tcp3_initialized: \initialized(&rules[3].protocol) && \initialized(&rules[3].publicPortMin) && \initialized(&rules[3].publicPortMax) && \initialized(&rules[3].privateInterface) && \initialized(&rules[3].privateIpAddr) && \initialized(&rules[3].privatePortMin) && \initialized(&rules[3].privatePortMax); */
 /*@ assert tcp3_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert tcp3_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert tcp3_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert tcp3_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,0,IPV4_PROTOCOL_UDP,lo,hi,privateInterface,ip,dest);
 /*@ assert udp0_ok: error==NO_ERROR; */
 /*@ assert udp0_protocol: rules[0].protocol==IPV4_PROTOCOL_UDP; */
 /*@ assert udp0_publicPortMin: rules[0].publicPortMin==lo; */
 /*@ assert udp0_publicPortMax: rules[0].publicPortMax==hi; */
 /*@ assert udp0_privateInterface: rules[0].privateInterface==privateInterface; */
 /*@ assert udp0_privateIpAddr: rules[0].privateIpAddr==ip; */
 /*@ assert udp0_privatePortMin: rules[0].privatePortMin==dest; */
 /*@ assert udp0_privatePortMax: rules[0].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert udp0_initialized: \initialized(&rules[0].protocol) && \initialized(&rules[0].publicPortMin) && \initialized(&rules[0].publicPortMax) && \initialized(&rules[0].privateInterface) && \initialized(&rules[0].privateIpAddr) && \initialized(&rules[0].privatePortMin) && \initialized(&rules[0].privatePortMax); */
 /*@ assert udp0_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert udp0_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert udp0_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert udp0_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(2,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,1,IPV4_PROTOCOL_UDP,lo,hi,privateInterface,ip,dest);
 /*@ assert udp1_ok: error==NO_ERROR; */
 /*@ assert udp1_protocol: rules[1].protocol==IPV4_PROTOCOL_UDP; */
 /*@ assert udp1_publicPortMin: rules[1].publicPortMin==lo; */
 /*@ assert udp1_publicPortMax: rules[1].publicPortMax==hi; */
 /*@ assert udp1_privateInterface: rules[1].privateInterface==privateInterface; */
 /*@ assert udp1_privateIpAddr: rules[1].privateIpAddr==ip; */
 /*@ assert udp1_privatePortMin: rules[1].privatePortMin==dest; */
 /*@ assert udp1_privatePortMax: rules[1].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert udp1_initialized: \initialized(&rules[1].protocol) && \initialized(&rules[1].publicPortMin) && \initialized(&rules[1].publicPortMax) && \initialized(&rules[1].privateInterface) && \initialized(&rules[1].privateIpAddr) && \initialized(&rules[1].privatePortMin) && \initialized(&rules[1].privatePortMax); */
 /*@ assert udp1_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert udp1_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert udp1_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert udp1_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(3,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,2,IPV4_PROTOCOL_UDP,lo,hi,privateInterface,ip,dest);
 /*@ assert udp2_ok: error==NO_ERROR; */
 /*@ assert udp2_protocol: rules[2].protocol==IPV4_PROTOCOL_UDP; */
 /*@ assert udp2_publicPortMin: rules[2].publicPortMin==lo; */
 /*@ assert udp2_publicPortMax: rules[2].publicPortMax==hi; */
 /*@ assert udp2_privateInterface: rules[2].privateInterface==privateInterface; */
 /*@ assert udp2_privateIpAddr: rules[2].privateIpAddr==ip; */
 /*@ assert udp2_privatePortMin: rules[2].privatePortMin==dest; */
 /*@ assert udp2_privatePortMax: rules[2].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert udp2_initialized: \initialized(&rules[2].protocol) && \initialized(&rules[2].publicPortMin) && \initialized(&rules[2].publicPortMax) && \initialized(&rules[2].privateInterface) && \initialized(&rules[2].privateIpAddr) && \initialized(&rules[2].privatePortMin) && \initialized(&rules[2].privatePortMax); */
 /*@ assert udp2_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert udp2_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert udp2_frame3: rules[3].protocol==UINT32_MAX; */
 /*@ assert udp2_parent: context.netContext==&net; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(4,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 error=natSetPortRangeForwardingRule(&context,3,IPV4_PROTOCOL_UDP,lo,hi,privateInterface,ip,dest);
 /*@ assert udp3_ok: error==NO_ERROR; */
 /*@ assert udp3_protocol: rules[3].protocol==IPV4_PROTOCOL_UDP; */
 /*@ assert udp3_publicPortMin: rules[3].publicPortMin==lo; */
 /*@ assert udp3_publicPortMax: rules[3].publicPortMax==hi; */
 /*@ assert udp3_privateInterface: rules[3].privateInterface==privateInterface; */
 /*@ assert udp3_privateIpAddr: rules[3].privateIpAddr==ip; */
 /*@ assert udp3_privatePortMin: rules[3].privatePortMin==dest; */
 /*@ assert udp3_privatePortMax: rules[3].privatePortMax==(dest+hi+65536-lo)%65536; */
 /*@ assert udp3_initialized: \initialized(&rules[3].protocol) && \initialized(&rules[3].publicPortMin) && \initialized(&rules[3].publicPortMax) && \initialized(&rules[3].privateInterface) && \initialized(&rules[3].privateIpAddr) && \initialized(&rules[3].privatePortMin) && \initialized(&rules[3].privatePortMax); */
 /*@ assert udp3_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert udp3_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert udp3_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert udp3_parent: context.netContext==&net; */
 }
 /*@ assert interface_unread: !\initialized(&iface.netContext); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert sessions_unread: !\initialized(&context.sessions); */
}
