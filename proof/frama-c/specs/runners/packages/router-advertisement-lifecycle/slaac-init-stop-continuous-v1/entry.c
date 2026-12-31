#include "core/net.h"
#include "ipv6/slaac.h"
_Static_assert(SLAAC_TRACE_LEVEL == 0, "captured no-log Init/Stop profile");
volatile unsigned proofSelector;
void proofCopiedLink(SlaacContext *c,NetInterface *i,bool_t up) { (void)c;(void)i;(void)up; }
void proofCopiedParse(SlaacContext *c,NdpRouterAdvMessage *m,size_t n) { (void)c;(void)m;(void)n; }
void proofSettings(void) { SlaacSettings s;slaacGetDefaultSettings(&s);/*@ assert default_interface: s.interface==\null; */}
void proofLifecycle(void) { SlaacSettings s;SlaacContext c;NetInterface i;NetContext n;slaacGetDefaultSettings(&s);s.interface=&i;i.netContext=&n;error_t a=slaacInit(&c,&s);error_t b=slaacStop(&c);/*@ assert results: a==NO_ERROR && b==NO_ERROR; */ /*@ assert attached_stopped: i.slaacContext==&c && c.running==FALSE; */}
void proofMutex(void) { osAcquireMutex(NULL);osReleaseMutex(NULL); }
void proofLock(void) { NetContext n;netLock(&n);netUnlock(&n); }
void proofInit(void) {
 SlaacContext c;SlaacSettings s;NetInterface i;NetContext n;error_t e;
 unsigned choice=proofSelector%4;
 if(choice==0) {e=slaacInit(NULL,&s);/*@ assert null_context: e==ERROR_INVALID_PARAMETER; */return;}
 if(choice==1) {e=slaacInit(&c,NULL);/*@ assert null_settings: e==ERROR_INVALID_PARAMETER; */return;}
 if(choice==2) {s.interface=NULL;e=slaacInit(&c,&s);/*@ assert null_interface: e==ERROR_INVALID_PARAMETER; */return;}
 s.interface=&i;i.netContext=&n;s.manualDnsConfig=proofSelector&1;s.linkChangeEvent=proofCopiedLink;s.parseRouterAdvCallback=proofCopiedParse;
 e=slaacInit(&c,&s);
 /*@ assert success: e==NO_ERROR; */
 /*@ assert attachment: i.slaacContext==&c; */
 /*@ assert field_copies: c.interface==&i && c.netContext==&n && c.manualDnsConfig==s.manualDnsConfig; */
 /*@ assert callbacks_copied: c.linkChangeEvent==proofCopiedLink && c.parseRouterAdvCallback==proofCopiedParse; */
 /*@ assert stopped: c.running==FALSE; */
}
void proofStop(void) {
 SlaacContext c;NetContext n;
 if(proofSelector&1) {error_t e=slaacStop(NULL);/*@ assert absent: e==ERROR_INVALID_PARAMETER; */return;}
 c.netContext=&n;error_t e=slaacStop(&c);/*@ assert success: e==NO_ERROR && c.running==FALSE; */
}
void proofReadonlyEarly(void) {
 static const SlaacContext c={0};SlaacSettings s;s.interface=NULL;
 error_t e=slaacInit((SlaacContext *)&c,&s);/*@ assert error: e==ERROR_INVALID_PARAMETER; */
}
#ifndef NEG_CASE
#define NEG_CASE 0
#endif
void proofNegative(void) {
 SlaacContext c;SlaacSettings s;NetInterface i;NetContext n;
#if NEG_CASE == 0
 (void)slaacInit(&c,&s);
#elif NEG_CASE == 1
 s.interface=&i;s.manualDnsConfig=TRUE;s.linkChangeEvent=NULL;s.parseRouterAdvCallback=NULL;(void)slaacInit(&c,&s);
#elif NEG_CASE == 2
 s.interface=&i;i.netContext=&n;s.linkChangeEvent=NULL;s.parseRouterAdvCallback=NULL;(void)slaacInit(&c,&s);
#elif NEG_CASE == 3
 s.interface=&i;i.netContext=&n;s.manualDnsConfig=TRUE;(void)slaacInit(&c,&s);
#elif NEG_CASE == 4
 (void)slaacStop(&c);
#elif NEG_CASE == 5
 union { SlaacContext context;SlaacSettings settings; } u;u.settings.interface=&i;i.netContext=&n;u.settings.manualDnsConfig=TRUE;u.settings.linkChangeEvent=NULL;u.settings.parseRouterAdvCallback=NULL;(void)slaacInit(&u.context,&u.settings);
#endif
}
/*@ ensures false_control: \false; */
void proofFalseInit(void) {(void)slaacInit(NULL,NULL);}
/*@ ensures false_control: \false; */
void proofFalseStop(void) {(void)slaacStop(NULL);}
/*@ ensures false_control: \false; */
void proofFalseMutex(void) {osAcquireMutex(NULL);}
/*@ ensures false_control: \false; */
void proofFalseSettings(void) {SlaacSettings s;slaacGetDefaultSettings(&s);}
void proofFalseSeparation(void) {int x;/*@ assert false_separation: \separated(&x,&x); */}
