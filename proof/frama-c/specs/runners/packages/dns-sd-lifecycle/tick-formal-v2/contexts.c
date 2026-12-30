#include "core/net.h"
#include "core/net_misc.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#define ONE DnsSdResponderContext c; DnsSdResponderService s; c.interface=NULL;c.numServices=1;c.services=&s
#define NAMED ONE; s.instanceName[0]='A';s.instanceName[1]=0;s.serviceName[0]='B';s.serviceName[1]=0
#define ACTIVE NetContext n={0};NetInterface ni={0};MdnsResponderContext mr={0};DnsSdResponderContext c={0};DnsSdResponderService s[2]={{0}};n.interfaces=&ni;n.numInterfaces=1;ni.netContext=&n;ni.mdnsResponderContext=&mr;mr.interface=&ni;mr.hostname[0]='n';mr.hostname[1]=0;c.netContext=&n;c.interface=&ni;c.services=s;c.numServices=1;c.numAnnouncements=2;s[0].context=&c;s[0].instanceName[0]='A';s[0].instanceName[1]=0;s[0].serviceName[0]='B';s[0].serviceName[1]=0;s[1].context=&c;s[1].instanceName[0]='C';s[1].serviceName[0]='D'
void nullTick(void){dnsSdResponderTick(NULL);}
void emptyTick(void){DnsSdResponderContext c;c.interface=NULL;c.numServices=0;dnsSdResponderTick(&c);/*@ assert c.numServices==0 && c.interface==\null; */}
void firstEmpty(void){ONE;s.instanceName[0]=0;dnsSdResponderTick(&c);/*@ assert s.instanceName[0]==0; */}
void secondEmpty(void){ONE;s.instanceName[0]='A';s.serviceName[0]=0;dnsSdResponderTick(&c);/*@ assert s.instanceName[0]=='A' && s.serviceName[0]==0; */}
void unknownState(void){NAMED;s.state=(MdnsState)99;dnsSdResponderTick(&c);/*@ assert s.state==99; */}
void waitingState(void){NAMED;s.state=MDNS_STATE_WAITING;dnsSdResponderTick(&c);/*@ assert s.state==MDNS_STATE_WAITING; */}
void initStopped(void){NAMED;s.state=MDNS_STATE_INIT;c.running=FALSE;dnsSdResponderTick(&c);/*@ assert s.state==MDNS_STATE_INIT; */}
void idleQuiet(void){NAMED;s.state=MDNS_STATE_IDLE;s.conflict=FALSE;dnsSdResponderTick(&c);/*@ assert s.state==MDNS_STATE_IDLE && s.conflict==0; */}
void mixedQuiet(void){DnsSdResponderContext c;DnsSdResponderService s[4];c.interface=NULL;c.services=s;c.numServices=4;s[0].instanceName[0]=0;s[1].instanceName[0]='A';s[1].serviceName[0]=0;s[2].instanceName[0]='A';s[2].serviceName[0]='B';s[2].state=MDNS_STATE_WAITING;s[3].instanceName[0]='A';s[3].serviceName[0]='B';s[3].state=MDNS_STATE_IDLE;s[3].conflict=FALSE;dnsSdResponderTick(&c);/*@ assert c.numServices==4 && s[2].state==MDNS_STATE_WAITING; */}
void initNoMdns(void){NAMED;NetInterface ni;c.interface=&ni;c.running=TRUE;ni.mdnsResponderContext=NULL;s.state=MDNS_STATE_INIT;dnsSdResponderTick(&c);/*@ assert s.state==MDNS_STATE_INIT; */}
void initMdnsWaiting(void){NAMED;NetInterface ni;MdnsResponderContext mr;c.interface=&ni;c.running=TRUE;ni.mdnsResponderContext=&mr;mr.state=MDNS_STATE_WAITING;s.state=MDNS_STATE_INIT;dnsSdResponderTick(&c);/*@ assert s.state==MDNS_STATE_INIT; */}
void initReady(void){ACTIVE;c.running=TRUE;mr.state=MDNS_STATE_IDLE;s[0].state=MDNS_STATE_INIT;dnsSdResponderTick(&c);/*@ assert s[0].state==MDNS_STATE_PROBING; */}
void idleConflict(void){ACTIVE;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert s[0].state==MDNS_STATE_PROBING && s[0].retransmitCount==0; */}
void probeConflict(void){ACTIVE;s[0].state=MDNS_STATE_PROBING;s[0].conflict=TRUE;s[0].retransmitCount=1;dnsSdResponderTick(&c);/*@ assert s[0].state==MDNS_STATE_PROBING && s[0].retransmitCount==0; */}
void probeTie(void){ACTIVE;s[0].state=MDNS_STATE_PROBING;s[0].tieBreakLost=TRUE;s[0].retransmitCount=1;dnsSdResponderTick(&c);/*@ assert s[0].timeout==MDNS_PROBE_DEFER_DELAY; */}
void probeFirstNominalDue(void){ACTIVE;systemTicks=0;s[0].state=MDNS_STATE_PROBING;s[0].timestamp=0;s[0].timeout=0;dnsSdResponderTick(&c);}
void probeDoneNominalDue(void){ACTIVE;systemTicks=0;s[0].state=MDNS_STATE_PROBING;s[0].timestamp=0;s[0].timeout=0;s[0].retransmitCount=MDNS_PROBE_NUM;dnsSdResponderTick(&c);}
void probeNoAnnouncements(void){ACTIVE;systemTicks=0;c.numAnnouncements=0;s[0].state=MDNS_STATE_PROBING;s[0].retransmitCount=MDNS_PROBE_NUM;dnsSdResponderTick(&c);}
void announceConflict(void){ACTIVE;s[0].state=MDNS_STATE_ANNOUNCING;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert s[0].state==MDNS_STATE_PROBING; */}
void announceFirstNominalDue(void){ACTIVE;systemTicks=0;s[0].state=MDNS_STATE_ANNOUNCING;dnsSdResponderTick(&c);}
void announceWrapNominalDue(void){ACTIVE;systemTicks=0;s[0].state=MDNS_STATE_ANNOUNCING;s[0].retransmitCount=~(uint_t)0;s[0].timeout=0x80000000U;s[0].timestamp=0x80000000U;dnsSdResponderTick(&c);}
void probeFutureNominal(void){ACTIVE;systemTicks=0;s[0].state=MDNS_STATE_PROBING;s[0].timeout=100;dnsSdResponderTick(&c);}
/* Actual callback bodies modify only documented fixture objects; no preservation assumption. */
void stopList(DnsSdResponderService *service,NetInterface *interface,MdnsState state){(void)interface;(void)state;service->context->numServices=0;systemTicks=123;}
void callbackTruncates(void){ACTIVE;c.numServices=2;c.stateChangeEvent=stopList;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert c.numServices==0 && s[0].state==MDNS_STATE_PROBING; */}
void callbackSparseTail(void){NetContext n;DnsSdResponderContext c;DnsSdResponderService s[2];c.interface=NULL;c.netContext=&n;c.numServices=2;c.services=s;c.stateChangeEvent=stopList;s[0].context=&c;s[0].instanceName[0]='A';s[0].serviceName[0]='B';s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert c.numServices==0; */}
static DnsSdResponderService alternate[2];
void redirectList(DnsSdResponderService *service,NetInterface *interface,MdnsState state){(void)interface;(void)state;service->context->services=alternate;service->context->interface=NULL;alternate[1].instanceName[0]=0;}
void callbackRedirects(void){ACTIVE;c.numServices=2;c.stateChangeEvent=redirectList;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert c.services==alternate && c.interface==\null; */}
void ordinaryNetTick(void){NetContext n={0};netTick(&n);}
void missingInterface(void){DnsSdResponderContext c;c.numServices=0;dnsSdResponderTick(&c);}
void missingCount(void){DnsSdResponderContext c;c.interface=NULL;dnsSdResponderTick(&c);}
void missingList(void){DnsSdResponderContext c;c.interface=NULL;c.numServices=1;dnsSdResponderTick(&c);}
void missingFirst(void){ONE;dnsSdResponderTick(&c);}
void missingSecond(void){ONE;s.instanceName[0]='A';dnsSdResponderTick(&c);}
void missingState(void){NAMED;dnsSdResponderTick(&c);}
void missingRunning(void){NAMED;s.state=MDNS_STATE_INIT;dnsSdResponderTick(&c);}
void missingConflict(void){NAMED;s.state=MDNS_STATE_IDLE;dnsSdResponderTick(&c);}
void nullListTick(void){DnsSdResponderContext c;c.interface=NULL;c.numServices=1;c.services=NULL;dnsSdResponderTick(&c);}
void falseNull(void){dnsSdResponderTick(NULL);/*@ assert negative_post: \false; */}
void falseQuiet(void){NAMED;s.state=(MdnsState)99;dnsSdResponderTick(&c);/*@ assert negative_post: s.state!=99; */}
void falseTransition(void){ACTIVE;s[0].state=MDNS_STATE_IDLE;s[0].conflict=TRUE;dnsSdResponderTick(&c);/*@ assert negative_post: s[0].state==MDNS_STATE_IDLE; */}
void falseClock(void){(void)osGetSystemTime();/*@ assert negative_post: \false; */}
