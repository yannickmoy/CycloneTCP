#include "core/tcp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Socket s;bool_t result;s.rttBusy=0;
 result=tcpComputeRto(&s);
 /*@ assert idle: result==FALSE && !\initialized(&s.sndUna) && !\initialized(&s.rto); */
 static const Socket readonly_idle={.rttBusy=0};
 result=tcpComputeRto((Socket *)&readonly_idle);
 /*@ assert readonly: result==FALSE; */
 s.rttBusy=-17;s.sndUna=0;s.rttSeqNum=0;
 result=tcpComputeRto(&s);
 /*@ assert pending: result==FALSE && !\initialized(&s.rttStartTime) && !\initialized(&s.rto); */
 s.sndUna=2147483648u;
 result=tcpComputeRto(&s);
 /*@ assert half_distance: result==FALSE && !\initialized(&s.rttStartTime) && !\initialized(&s.srtt); */
 static const Socket readonly_pending={.rttBusy=-17,.sndUna=0,.rttSeqNum=0};
 result=tcpComputeRto((Socket *)&readonly_pending);
 /*@ assert readonly_pending: result==FALSE; */
 s.rttBusy=-1;s.sndUna=0;s.rttSeqNum=UINT32_MAX;s.rttStartTime=UINT32_MAX;s.srtt=0;s.rttvar=0;systemTicks=0;
 result=tcpComputeRto(&s);
 /*@ assert first: result==TRUE && s.rttBusy==FALSE && s.rttvar==s.srtt/2 && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO; */
 s.rttBusy=Frama_C_interval(INT32_MIN,INT32_MAX);s.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rttSeqNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 s.rttStartTime=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.srtt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rttvar=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rto=17;systemTicks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=tcpComputeRto(&s);
 /*@ assert general: result==FALSE || (s.rttBusy==FALSE && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO); */
}
