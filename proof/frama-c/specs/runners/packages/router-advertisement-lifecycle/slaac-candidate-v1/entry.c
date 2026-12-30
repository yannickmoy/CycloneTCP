#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/ipv6_misc.h"
_Static_assert(IPV6_ADDR_LIST_SIZE == 3, "measured address profile");
_Static_assert(SLAAC_TRACE_LEVEL == 0, "no logging Start scope");
volatile unsigned proofSelector = 0;
void proofMutex(void) { osAcquireMutex(NULL); osReleaseMutex(NULL); }
void proofLock(void) { NetContext net; netLock(&net); netUnlock(&net); }
void proofFlush(void) {
 NetInterface interface;
 for(unsigned k=0;k<3;k++) { interface.ipv6Context.addrList[k].validLifetime = (proofSelector >> k) & 1; if(interface.ipv6Context.addrList[k].validLifetime) interface.ipv6Context.addrList[k].permanent=TRUE; }
 ipv6FlushAddrList(&interface);
}
void proofStart(void) {
 NetContext net; NetInterface interface; SlaacContext context;
 if(proofSelector % 4 == 0) { error_t e=slaacStart(NULL); /*@ assert null_result: e==ERROR_INVALID_PARAMETER; */ return; }
 context.netContext=&net; context.interface=&interface; context.manualDnsConfig=TRUE; interface.linkState=FALSE;
 for(unsigned k=0;k<3;k++) { interface.ipv6Context.addrList[k].validLifetime = (proofSelector >> k) & 1; if(interface.ipv6Context.addrList[k].validLifetime) interface.ipv6Context.addrList[k].permanent=TRUE; }
 error_t e=slaacStart(&context);
 /*@ assert start_result: e==NO_ERROR; */
 /*@ assert start_running: context.running==TRUE; */
 /*@ assert start_net: context.netContext==&net; */
}
void proofDeinit(void) {
 NetContext net; NetInterface interface; SlaacContext context;
 if(proofSelector % 3 == 0) { slaacDeinit(NULL); return; }
 context.netContext=&net; context.interface=&interface;
 slaacDeinit(&context);
 /*@ assert detached: interface.slaacContext==\null; */
 /*@ assert cleared_flags: context.running==0 && context.manualDnsConfig==0 && context.configUpdated==0; */
 /*@ assert cleared_net: context.netContext==\null && context.interface==\null; */
}
void proofOrdinary(void) {
 NetContext net; NetInterface interface; SlaacContext context;
 context.netContext=&net; context.interface=&interface; context.manualDnsConfig=FALSE; interface.linkState=FALSE;
 for(unsigned k=0;k<3;k++) interface.ipv6Context.addrList[k].validLifetime=0;
 (void)slaacStart(&context);
}
void proofNegative(void) {
 NetContext net; NetInterface interface; SlaacContext context;
#if NEG_CASE == 0
 slaacStart(&context);
#elif NEG_CASE == 1
 context.netContext=&net; slaacStart(&context);
#elif NEG_CASE == 2
 context.netContext=&net; context.interface=&interface; slaacStart(&context);
#elif NEG_CASE == 3
 context.netContext=&net; context.interface=&interface; context.manualDnsConfig=TRUE; slaacStart(&context);
#elif NEG_CASE == 4
 context.netContext=&net; context.interface=&interface; context.manualDnsConfig=TRUE; interface.linkState=FALSE; slaacStart(&context);
#elif NEG_CASE == 5
 context.netContext=&net; context.interface=&interface; context.manualDnsConfig=TRUE; interface.linkState=FALSE;
 for(unsigned k=0;k<3;k++) interface.ipv6Context.addrList[k].validLifetime=0;
 interface.ipv6Context.addrList[0].validLifetime=1; slaacStart(&context);
#elif NEG_CASE == 6
 slaacDeinit(&context);
#elif NEG_CASE == 7
 context.netContext=&net; slaacDeinit(&context);
#elif NEG_CASE == 8
 context.netContext=&net; context.interface=NULL; slaacDeinit(&context);
#else
#error Unsupported negative
#endif
}
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseStart(void) { (void)slaacStart(NULL); }
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseDeinit(void) { slaacDeinit(NULL); }
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseMutex(void) { osAcquireMutex(NULL); }
void proofFalseSeparation(void) { int x=0; slaacDeinit(NULL); /*@ assert false_separation: \separated(&x,&x); */ }
