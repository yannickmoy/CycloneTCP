#include "mibs/mib2_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(MIB2_SUPPORT==ENABLED,"Substantive MIB-II profile");
void proofEvaGeneratedEntry(void) {
 struct { uint32_t left;Mib2TcpGroup group;uint32_t right; } box;
 uint32_t left=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX),right=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=left;box.right=right;
 mib2InitTcpGroup(&box.group);
 /*@ assert fresh_defaults: box.group.tcpRtoAlgorithm==MIB2_TCP_RTO_ALGORITHM_VANJ && box.group.tcpRtoMin==TCP_MIN_RTO && box.group.tcpRtoMax==TCP_MAX_RTO && box.group.tcpMaxConn==SOCKET_MAX_COUNT; */
 /*@ assert fresh_initialized: \initialized(&box.group.tcpRtoAlgorithm) && \initialized(&box.group.tcpRtoMin) && \initialized(&box.group.tcpRtoMax) && \initialized(&box.group.tcpMaxConn); */
 /*@ assert untouched_unwritten: !\initialized(&box.group.tcpActiveOpens) && !\initialized(&box.group.tcpPassiveOpens) && !\initialized(&box.group.tcpAttemptFails) && !\initialized(&box.group.tcpEstabResets) && !\initialized(&box.group.tcpInSegs) && !\initialized(&box.group.tcpOutSegs) && !\initialized(&box.group.tcpRetransSegs) && !\initialized(&box.group.tcpInErrs) && !\initialized(&box.group.tcpOutRsts); */
 /*@ assert fresh_guards: box.left==left && box.right==right; */
 box.group.tcpRtoAlgorithm=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 box.group.tcpRtoMin=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 box.group.tcpRtoMax=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 box.group.tcpMaxConn=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 uint32_t old_tcpActiveOpens=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpActiveOpens=old_tcpActiveOpens;
 uint32_t old_tcpPassiveOpens=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpPassiveOpens=old_tcpPassiveOpens;
 uint32_t old_tcpAttemptFails=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpAttemptFails=old_tcpAttemptFails;
 uint32_t old_tcpEstabResets=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpEstabResets=old_tcpEstabResets;
 uint32_t old_tcpInSegs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpInSegs=old_tcpInSegs;
 uint32_t old_tcpOutSegs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpOutSegs=old_tcpOutSegs;
 uint32_t old_tcpRetransSegs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpRetransSegs=old_tcpRetransSegs;
 uint32_t old_tcpInErrs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpInErrs=old_tcpInErrs;
 uint32_t old_tcpOutRsts=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.tcpOutRsts=old_tcpOutRsts;
 mib2InitTcpGroup(&box.group);
 /*@ assert reset_defaults: box.group.tcpRtoAlgorithm==MIB2_TCP_RTO_ALGORITHM_VANJ && box.group.tcpRtoMin==TCP_MIN_RTO && box.group.tcpRtoMax==TCP_MAX_RTO && box.group.tcpMaxConn==SOCKET_MAX_COUNT; */
 /*@ assert counters_frame: box.group.tcpActiveOpens==old_tcpActiveOpens && box.group.tcpPassiveOpens==old_tcpPassiveOpens && box.group.tcpAttemptFails==old_tcpAttemptFails && box.group.tcpEstabResets==old_tcpEstabResets && box.group.tcpInSegs==old_tcpInSegs && box.group.tcpOutSegs==old_tcpOutSegs && box.group.tcpRetransSegs==old_tcpRetransSegs && box.group.tcpInErrs==old_tcpInErrs && box.group.tcpOutRsts==old_tcpOutRsts; */
 /*@ assert reset_guards: box.left==left && box.right==right; */
 mib2InitTcpGroup(&box.group);
 /*@ assert repeat_defaults: box.group.tcpRtoAlgorithm==MIB2_TCP_RTO_ALGORITHM_VANJ && box.group.tcpRtoMin==TCP_MIN_RTO && box.group.tcpRtoMax==TCP_MAX_RTO && box.group.tcpMaxConn==SOCKET_MAX_COUNT; */
 /*@ assert repeat_counters_frame: box.group.tcpActiveOpens==old_tcpActiveOpens && box.group.tcpPassiveOpens==old_tcpPassiveOpens && box.group.tcpAttemptFails==old_tcpAttemptFails && box.group.tcpEstabResets==old_tcpEstabResets && box.group.tcpInSegs==old_tcpInSegs && box.group.tcpOutSegs==old_tcpOutSegs && box.group.tcpRetransSegs==old_tcpRetransSegs && box.group.tcpInErrs==old_tcpInErrs && box.group.tcpOutRsts==old_tcpOutRsts; */
 /*@ assert repeat_guards: box.left==left && box.right==right; */
}
