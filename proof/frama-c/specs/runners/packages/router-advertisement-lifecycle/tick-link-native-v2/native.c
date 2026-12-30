#include "core/net.h"
#include "ipv6/ndp_router_adv.h"
#include "ipv6/ndp_router_adv_misc.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

error_t ndpSendRouterAdv(NdpRouterAdvContext *context, uint16_t lifetime)
{ (void)context; (void)lifetime; fputs("EXCLUDED_SEND\n", stderr); abort(); }
uint32_t netGenerateRandRange(NetContext *context, uint32_t lower, uint32_t upper)
{ (void)context; (void)lower; (void)upper; fputs("EXCLUDED_RANGE\n", stderr); abort(); }

static void tick_checks(void)
{
   unsigned calls=0;
   const systime_t clocks[]={0,1,1234567,UINT32_MAX};
   ndpRouterAdvTick(NULL); calls++;
   for(unsigned k=0;k<4;k++) for(unsigned mode=0;mode<3;mode++) {
      NetInterface interface;
      NdpRouterAdvContext context;
      context.interface=&interface;
      context.timestamp=17; context.timeout=29; context.routerAdvCount=7;
      interface.linkState=mode!=0;
      if(mode!=0) context.running=mode==2;
      if(mode==2) interface.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_DEPRECATED;
      systemTicks=clocks[k];
      ndpRouterAdvTick(&context); calls++;
      assert(context.timestamp==17 && context.timeout==29 && context.routerAdvCount==7);
      assert(systemTicks==clocks[k]);
   }
   static const NetInterface readonly_interface={.linkState=FALSE};
   static const NdpRouterAdvContext readonly_context={.interface=(NetInterface *)&readonly_interface};
   ndpRouterAdvTick((NdpRouterAdvContext *)&readonly_context); calls++;
   printf("TICK restricted=%u\n",calls);
}

static void link_checks(void)
{
   unsigned calls=0;
   const systime_t clocks[]={0,1,1234567,UINT32_MAX};
   ndpRouterAdvLinkChangeEvent(NULL); calls++;
   for(unsigned k=0;k<4;k++) for(unsigned mask=0;mask<8;mask++) {
      NetInterface interface;
      NdpRouterAdvContext context;
      context.interface=mask?&interface:NULL;
      context.curHopLimit=(mask&1)?61:0;
      context.reachableTime=(mask&2)?31234:0;
      context.retransTimer=(mask&4)?907:0;
      interface.ipv6Context.curHopLimit=19;
      interface.ndpContext.reachableTime=27;
      interface.ndpContext.retransTimer=39;
      systemTicks=clocks[k];
      ndpRouterAdvLinkChangeEvent(&context); calls++;
      assert(context.timestamp==clocks[k] && context.timeout==0 && context.routerAdvCount==0);
      assert(interface.ipv6Context.curHopLimit==((mask&1)?61:19));
      assert(interface.ndpContext.reachableTime==((mask&2)?31234:27));
      assert(interface.ndpContext.retransTimer==((mask&4)?907:39));
      assert(context.curHopLimit==((mask&1)?61:0));
      assert(context.reachableTime==((mask&2)?31234:0));
      assert(context.retransTimer==((mask&4)?907:0));
   }
   printf("LINK restricted=%u\n",calls);
}

static void ordinary_tick(void)
{
   NetInterface interface;
   NdpRouterAdvContext context;
   context.interface=&interface; interface.linkState=TRUE; context.running=TRUE;
   interface.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;
   context.timestamp=0; context.timeout=100; context.routerAdvCount=9;
   systemTicks=1; ndpRouterAdvTick(&context);
   assert(context.timestamp==0 && context.timeout==100 && context.routerAdvCount==9);
   puts("TICK outside_candidate_not_expired=1");
}

static void helper_checks(void)
{
   NetInterface interface;
   for(unsigned i=0;i<4;i++) {
      interface.ipv6Context.addrList[0].state=(Ipv6AddrState)i;
      assert(ipv6GetLinkLocalAddrState(&interface)==(Ipv6AddrState)i);
   }
   assert(ipv6GetLinkLocalAddrState(NULL)==IPV6_ADDR_STATE_INVALID);
   for(unsigned i=0;i<4;i++) { systemTicks=i*111; assert(osGetSystemTime()==i*111); }
   puts("HELPERS getter=5 clock=4");
}

int main(int argc,char **argv)
{
   assert(argc==2);
   if(!strcmp(argv[1],"tick"))tick_checks();
   else if(!strcmp(argv[1],"link"))link_checks();
   else if(!strcmp(argv[1],"ordinary"))ordinary_tick();
   else if(!strcmp(argv[1],"helpers"))helper_checks();
   else if(!strcmp(argv[1],"direct-send"))ndpSendRouterAdv(NULL,0);
   else if(!strcmp(argv[1],"direct-range"))netGenerateRandRange(NULL,0,0);
   else if(!strcmp(argv[1],"expired-send")) {
      NetInterface interface; NdpRouterAdvContext context;
      context.interface=&interface; interface.linkState=TRUE; context.running=TRUE;
      interface.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;
      context.timestamp=0; context.timeout=0; context.defaultLifetime=1;
      systemTicks=1; ndpRouterAdvTick(&context);
   }
   else if(!strcmp(argv[1],"false-tick")) { ndpRouterAdvTick(NULL); assert(!"FALSE_TICK"); }
   else if(!strcmp(argv[1],"false-link")) { ndpRouterAdvLinkChangeEvent(NULL); assert(!"FALSE_LINK"); }
   else if(!strcmp(argv[1],"false-getter")) { (void)ipv6GetLinkLocalAddrState(NULL); assert(!"FALSE_GETTER"); }
   else if(!strcmp(argv[1],"false-clock")) { (void)osGetSystemTime(); assert(!"FALSE_CLOCK"); }
   else assert(!"UNKNOWN_MODE");
   return 0;
}
