#include "core/net.h"
#include "igmp/igmp_snooping.h"
#include "igmp/igmp_snooping_misc.h"
#include "igmp/igmp_debug.h"
#include "mld/mld_debug.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>

static void testPorts(void)
{
   NetContext net = {0};
   NetInterface interface = {0};
   IgmpSnoopingContext context;
   IgmpSnoopingSettings settings;
   IgmpSnoopingPort ports[33] = {0};
   IgmpSnoopingGroup groups[2] = {0};
   const uint_t sizes[] = {0, 1, 31, 32, 33, UINT_MAX};
   size_t i;
   interface.netContext = &net;
   igmpSnoopingGetDefaultSettings(&settings);
   settings.interface = &interface;
   settings.ports = ports;
   settings.groups = groups;
   settings.numGroups = 2;
   assert(igmpSnoopingInit(NULL, &settings) == ERROR_INVALID_PARAMETER);
   assert(igmpSnoopingInit(&context, NULL) == ERROR_INVALID_PARAMETER);
   for(i = 0; i < sizeof(sizes) / sizeof(sizes[0]); i++)
   {
      unsigned char oldContext[sizeof(context)];
      unsigned char oldInterface[sizeof(interface)];
      unsigned char oldGroups[sizeof(groups)];
      memset(&context, 0xA5, sizeof(context));
      memset(groups, 0, sizeof(groups));
      settings.numPorts = sizes[i];
      memcpy(oldContext, &context, sizeof(context));
      memcpy(oldInterface, &interface, sizeof(interface));
      memcpy(oldGroups, groups, sizeof(groups));
      error_t err = igmpSnoopingInit(&context, &settings);
      if(sizes[i] == 0 || sizes[i] > 32)
      {
         assert(err == ERROR_INVALID_PARAMETER);
         assert(!memcmp(oldContext, &context, sizeof(context)));
         assert(!memcmp(oldInterface, &interface, sizeof(interface)));
         assert(!memcmp(oldGroups, groups, sizeof(groups)));
      }
      else
      {
         assert(err == NO_ERROR && context.numPorts == sizes[i]);
         assert(interface.igmpSnoopingContext == &context);
         assert(groups[0].state == IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT);
         assert(groups[1].state == IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT);
      }
   }
   // Direct malformed-context defense is separate from accepted Init settings.
   memset(&context, 0, sizeof(context));
   context.interface = &interface;
   context.ports = ports;
   context.numPorts = 33;
   context.groups = groups;
   context.numGroups = 2;
   for(i = 0; i < 33; i++)
   {
      memset(ports, 0, sizeof(ports));
      ports[i].routerPresent = TRUE;
      uint32_t expected = i < 32 ? (UINT32_C(1) << i) : 0;
      assert(igmpSnoopingGetRouterPorts(&context) == expected);
   }
   for(i = 0; i < 33; i++) ports[i].routerPresent = TRUE;
   assert(igmpSnoopingGetRouterPorts(&context) == UINT32_MAX);
   context.numPorts = UINT_MAX;
   assert(igmpSnoopingGetRouterPorts(&context) == UINT32_MAX);
   context.numPorts = 33;
   memset(groups, 0, sizeof(groups));
   groups[0].state = IGMP_SNOOPING_GROUP_STATE_MEMBERS_PRESENT;
   groups[0].addr = IPV4_ADDR(239, 1, 2, 3);
   for(i = 0; i <= 33; i++)
   {
      groups[0].port = i;
      igmpSnoopingUpdateStaticFdbEntry(&context, groups[0].addr);
   }
   assert(igmpSnoopingGetFloodPorts(&context, 32) == UINT32_C(0x7FFFFFFF));
   assert(igmpSnoopingGetFloodPorts(&context, 33) == UINT32_MAX);
   puts("PORTS init6 null2 router35 fdb34 flood2 PASS");
}

static void testNames(void)
{
   const IgmpParamName a[] = {{9,"first"},{9,"second"},{10,NULL}};
   const MldParamName b[] = {{9,"first"},{9,"second"},{10,NULL}};
   assert(!strcmp(igmpGetParamName(1,NULL,0),"Unknown"));
   assert(!strcmp(mldGetParamName(1,NULL,0),"Unknown"));
   assert(igmpGetParamName(9,a,3) == a[0].name);
   assert(mldGetParamName(9,b,3) == b[0].name);
   assert(igmpGetParamName(10,a,3) == NULL);
   assert(mldGetParamName(10,b,3) == NULL);
   assert(!strcmp(igmpGetParamName(11,a,3),"Unknown"));
   assert(!strcmp(mldGetParamName(11,b,3),"Unknown"));
   puts("NAMES empty first_duplicate null_name missing 8 PASS");
}

static void testQqic(void)
{
   IgmpMembershipQueryV3 a = {0};
   MldListenerQueryV2 b = {0};
   const uint16_t response[] = {0,129,255};
   unsigned int code, k;
   for(code = 0; code < 256; code++)
   {
      for(k = 0; k < 3; k++)
      {
         a.qqic = code;
         a.maxRespCode = response[k];
         b.qqic = code;
         b.maxRespCode = htons(response[k]);
         printf("CHECK IGMP %u %u\n",code,response[k]);
         igmpDumpMembershipQueryV3(&a,sizeof(a));
         printf("CHECK MLD %u %u\n",code,response[k]);
         mldDumpQueryV2(&b,sizeof(b));
      }
   }
   puts("QQIC 1536 actual_debug_calls");
}

static void testHighPort(bool_t router)
{
   NetInterface interface = {0};
   IgmpSnoopingPort ports[33] = {0};
   IgmpSnoopingGroup groups[1] = {0};
   IgmpSnoopingContext context = {0};
   context.interface = &interface;
   context.numPorts = 33;
   context.ports = ports;
   context.numGroups = 1;
   context.groups = groups;
   if(router)
   {
      ports[32].routerPresent = TRUE;
      assert(igmpSnoopingGetRouterPorts(&context) == 0);
   }
   else
   {
      groups[0].state = IGMP_SNOOPING_GROUP_STATE_MEMBERS_PRESENT;
      groups[0].addr = IPV4_ADDR(239,1,2,3);
      groups[0].port = 33;
      igmpSnoopingUpdateStaticFdbEntry(&context, groups[0].addr);
   }
   puts("HIGH_PORT_DEFENSE PASS");
}

int main(int argc, char **argv)
{
   assert(argc == 2);
   if(!strcmp(argv[1],"ports")) testPorts();
   else if(!strcmp(argv[1],"names")) testNames();
   else if(!strcmp(argv[1],"qqic")) testQqic();
   else if(!strcmp(argv[1],"router-high")) testHighPort(TRUE);
   else if(!strcmp(argv[1],"fdb-high")) testHighPort(FALSE);
   else assert(0);
   return 0;
}
