#include "igmp/igmp_snooping.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;IgmpSnoopingSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 IgmpSnoopingSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_numPorts: !\initialized(&settings->numPorts); */
 /*@ assert unwritten_ports: !\initialized(&settings->ports); */
 /*@ assert unwritten_numGroups: !\initialized(&settings->numGroups); */
 /*@ assert unwritten_groups: !\initialized(&settings->groups); */
 /*@ assert unwritten_floodReports: !\initialized(&settings->floodReports); */
 /*@ assert unwritten_floodUnknownMulticastPackets: !\initialized(&settings->floodUnknownMulticastPackets); */
 /*@ assert unwritten_lastMemberQueryTime: !\initialized(&settings->lastMemberQueryTime); */
 igmpSnoopingGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_numPorts: settings->numPorts==0 && \initialized(&settings->numPorts); */
 /*@ assert default_ports: settings->ports==\null && \initialized(&settings->ports); */
 /*@ assert default_numGroups: settings->numGroups==0 && \initialized(&settings->numGroups); */
 /*@ assert default_groups: settings->groups==\null && \initialized(&settings->groups); */
 /*@ assert default_floodReports: settings->floodReports==FALSE && \initialized(&settings->floodReports); */
 /*@ assert default_floodUnknownMulticastPackets: settings->floodUnknownMulticastPackets==TRUE && \initialized(&settings->floodUnknownMulticastPackets); */
 /*@ assert default_lastMemberQueryTime: settings->lastMemberQueryTime==IGMP_LAST_MEMBER_QUERY_TIME && \initialized(&settings->lastMemberQueryTime); */
 NetInterface interface;settings->interface=&interface+1;
 settings->numPorts=1;
 settings->numGroups=1;
 settings->floodReports=1;
 settings->floodUnknownMulticastPackets=0;
 settings->lastMemberQueryTime=0;
 igmpSnoopingGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->numPorts==0 && settings->ports==\null && settings->numGroups==0 && settings->groups==\null && settings->floodReports==FALSE && settings->floodUnknownMulticastPackets==TRUE && settings->lastMemberQueryTime==IGMP_LAST_MEMBER_QUERY_TIME; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
