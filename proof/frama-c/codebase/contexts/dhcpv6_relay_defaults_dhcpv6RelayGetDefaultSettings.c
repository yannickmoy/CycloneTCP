#include "dhcpv6/dhcpv6_relay.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV6_SUPPORT==ENABLED && DHCPV6_RELAY_SUPPORT==ENABLED && DHCPV6_RELAY_MAX_CLIENT_INTERFACES==8,"Reviewed active relay and default capacity");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;Dhcpv6RelaySettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 Dhcpv6RelaySettings *settings=&box.settings;
 /*@ assert initial_task: !\initialized(&settings->task.stackSize); */
 /*@ assert initial_server: !\initialized(&settings->serverInterface); */
 /*@ assert initial_count: !\initialized(&settings->numClientInterfaces); */
 /*@ assert initial_clients: !\initialized(&settings->clientInterfaces[0]); */
 /*@ assert initial_address: !\initialized(&settings->serverIpAddr); */
 dhcpv6RelayGetDefaultSettings(settings);
 /*@ assert task: settings->task.stackSize==DHCPV6_RELAY_STACK_SIZE && settings->task.priority==DHCPV6_RELAY_PRIORITY; */
 /*@ assert task_initialized: \initialized(&settings->task.stackSize) && \initialized(&settings->task.priority); */
 /*@ assert server: settings->serverInterface==\null && \initialized(&settings->serverInterface); */
 /*@ assert count: settings->numClientInterfaces==0 && \initialized(&settings->numClientInterfaces); */
 /*@ assert clients: \forall integer k; 0 <= k < DHCPV6_RELAY_MAX_CLIENT_INTERFACES ==> settings->clientInterfaces[k]==\null; */
 /*@ assert clients_initialized: \initialized(&settings->clientInterfaces[0 .. DHCPV6_RELAY_MAX_CLIENT_INTERFACES - 1]); */
 /*@ assert address: settings->serverIpAddr==DHCPV6_ALL_SERVERS_ADDR; */
 /*@ assert address_initialized: \initialized(&settings->serverIpAddr); */
 NetInterface interface;settings->serverInterface=&interface+1;
 settings->clientInterfaces[0]=&interface;settings->clientInterfaces[7]=&interface+1;
 settings->task.stackSize=SIZE_MAX;settings->task.priority=UINT32_MAX;settings->numClientInterfaces=UINT32_MAX;
 dhcpv6RelayGetDefaultSettings(settings);
 /*@ assert repeated: settings->serverInterface==\null && settings->numClientInterfaces==0 && settings->task.stackSize==DHCPV6_RELAY_STACK_SIZE && settings->task.priority==DHCPV6_RELAY_PRIORITY; */
 /*@ assert repeated_clients: settings->clientInterfaces[0]==\null && settings->clientInterfaces[7]==\null; */
 /*@ assert preserved_markers: box.left==marker && box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
