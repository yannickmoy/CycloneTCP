#include "igmp/igmp_router.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;IgmpRouterSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 IgmpRouterSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_version: !\initialized(&settings->version); */
 /*@ assert unwritten_numGroups: !\initialized(&settings->numGroups); */
 /*@ assert unwritten_groups: !\initialized(&settings->groups); */
 /*@ assert unwritten_addMcastRouteCallback: !\initialized(&settings->addMcastRouteCallback); */
 /*@ assert unwritten_deleteMcastRouteCallback: !\initialized(&settings->deleteMcastRouteCallback); */
 igmpRouterGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_version: settings->version==IGMP_VERSION_2 && \initialized(&settings->version); */
 /*@ assert default_numGroups: settings->numGroups==0 && \initialized(&settings->numGroups); */
 /*@ assert default_groups: settings->groups==\null && \initialized(&settings->groups); */
 /*@ assert default_addMcastRouteCallback: settings->addMcastRouteCallback==\null && \initialized(&settings->addMcastRouteCallback); */
 /*@ assert default_deleteMcastRouteCallback: settings->deleteMcastRouteCallback==\null && \initialized(&settings->deleteMcastRouteCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->version=0;
 settings->numGroups=1;
 igmpRouterGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->version==IGMP_VERSION_2 && settings->numGroups==0 && settings->groups==\null && settings->addMcastRouteCallback==\null && settings->deleteMcastRouteCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
