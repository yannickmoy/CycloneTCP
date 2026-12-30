#include "core/net.h"
#include "ipv6/ndp_router_adv.h"
#include "ipv6/ndp_router_adv_misc.h"
volatile unsigned proofSelector = 0;

void proofClock(void)
{
   systime_t value = osGetSystemTime();
   /*@ assert returned_initialized: \initialized(&value); */
}

void proofGetter(void)
{
   NetInterface interface;
   unsigned mode = proofSelector % 4;
   interface.ipv6Context.addrList[0].state = (Ipv6AddrState) mode;
   Ipv6AddrState value = ipv6GetLinkLocalAddrState(&interface);
   /*@ assert getter_value: value == mode; */
   value = ipv6GetLinkLocalAddrState(NULL);
   /*@ assert getter_null: value == IPV6_ADDR_STATE_INVALID; */
}

void proofTick(void)
{
   NetInterface interface;
   NdpRouterAdvContext context;
   unsigned mode = proofSelector % 4;
   context.interface = &interface;
   context.timestamp = 17;
   context.timeout = 29;
   context.routerAdvCount = 7;
   if(mode == 0) {
      ndpRouterAdvTick(NULL);
      return;
   }
   interface.linkState = mode != 1;
   if(mode != 1) context.running = mode == 3;
   if(mode == 3) interface.ipv6Context.addrList[0].state = IPV6_ADDR_STATE_DEPRECATED;
   ndpRouterAdvTick(&context);
   /*@ assert tick_time_frame: context.timestamp == 17; */
   /*@ assert tick_timeout_frame: context.timeout == 29; */
   /*@ assert tick_count_frame: context.routerAdvCount == 7; */
}

void proofLink(void)
{
   NetInterface interface;
   NdpRouterAdvContext context;
   unsigned mask = proofSelector % 9;
   if(mask == 8) { ndpRouterAdvLinkChangeEvent(NULL); return; }
   context.interface = mask == 0 ? NULL : &interface;
   context.curHopLimit = (mask & 1) ? 61 : 0;
   context.reachableTime = (mask & 2) ? 31234 : 0;
   context.retransTimer = (mask & 4) ? 907 : 0;
   interface.ipv6Context.curHopLimit = 19;
   interface.ndpContext.reachableTime = 27;
   interface.ndpContext.retransTimer = 39;
   ndpRouterAdvLinkChangeEvent(&context);
   /*@ assert link_reset: context.timeout == 0 && context.routerAdvCount == 0; */
   /*@ assert link_clock_init: \initialized(&context.timestamp); */
   /*@ assert link_hop: interface.ipv6Context.curHopLimit == ((mask & 1) ? 61 : 19); */
   /*@ assert link_reachable: interface.ndpContext.reachableTime == ((mask & 2) ? 31234 : 27); */
   /*@ assert link_retrans: interface.ndpContext.retransTimer == ((mask & 4) ? 907 : 39); */
}

/* Legitimate preferred-running/not-yet-expired timer lies outside quiet Tick. */
void proofOrdinaryTick(void)
{
   NetInterface interface;
   NdpRouterAdvContext context;
   context.interface = &interface;
   interface.linkState = TRUE;
   context.running = TRUE;
   interface.ipv6Context.addrList[0].state = IPV6_ADDR_STATE_PREFERRED;
   context.timestamp = 0;
   context.timeout = 100;
   systemTicks = 1;
   ndpRouterAdvTick(&context);
}

void proofNegative(void)
{
   NetInterface interface;
   NdpRouterAdvContext context;
#if NEG_CASE == 0
   ndpRouterAdvTick(&context); /* missing interface initialization */
#elif NEG_CASE == 1
   context.interface = &interface;
   ndpRouterAdvTick(&context); /* missing link initialization */
#elif NEG_CASE == 2
   context.interface = &interface; interface.linkState = TRUE;
   ndpRouterAdvTick(&context); /* missing running initialization */
#elif NEG_CASE == 3
   context.interface = &interface; interface.linkState = TRUE; context.running = TRUE;
   ndpRouterAdvTick(&context); /* missing state initialization */
#elif NEG_CASE == 4
   context.interface = NULL; context.curHopLimit = 1; context.reachableTime = 0; context.retransTimer = 0;
   ndpRouterAdvLinkChangeEvent(&context); /* reached interface invalid */
#elif NEG_CASE == 5
   context.interface = NULL; context.curHopLimit = 0; context.reachableTime = 0;
   ndpRouterAdvLinkChangeEvent(&context); /* missing retransTimer initialization */
#elif NEG_CASE == 6
   (void) ipv6GetLinkLocalAddrState(&interface); /* uninitialized reached state */
#else
#error unsupported NEG_CASE
#endif
}

/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseTick(void) { ndpRouterAdvTick(NULL); }
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseLink(void) { ndpRouterAdvLinkChangeEvent(NULL); }
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseGetter(void) { (void) ipv6GetLinkLocalAddrState(NULL); }
/*@ terminates \true; exits \false; ensures false_control: \false; */
void proofFalseClock(void) { (void) osGetSystemTime(); }

void proofFalseSeparation(void)
{
   int x = 0;
   ndpRouterAdvTick(NULL);
   /*@ assert false_separation: \separated(&x, &x); */
}
