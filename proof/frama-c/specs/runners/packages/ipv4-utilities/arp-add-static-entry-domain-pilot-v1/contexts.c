#include "core/net.h"
#include "ipv4/arp.h"
static const NetInterface add_readonly_iface={0};
void addNullInterface(void)
{
 MacAddr add_unused_mac;
 error_t add_error=arpAddStaticEntry(NULL,0x0100000AU,&add_unused_mac);
 /*@ assert returned_error: add_error == ERROR_INVALID_PARAMETER; */
}
void addNullMacInitializedContextPointer(void)
{
 NetInterface add_iface;
 NetContext add_context;
 add_iface.netContext=&add_context;
 error_t add_error=arpAddStaticEntry(&add_iface,0x0100000AU,NULL);
 /*@ assert returned_error: add_error == ERROR_INVALID_PARAMETER; */
}
void addNullMacUnusedContextPointer(void)
{
 NetInterface add_iface;
 error_t add_error=arpAddStaticEntry(&add_iface,0x0100000AU,NULL);
 /*@ assert returned_error: add_error == ERROR_INVALID_PARAMETER; */
}
void addNullMacReadonlyInterface(void)
{
 error_t add_error=arpAddStaticEntry((NetInterface*)&add_readonly_iface,0x0100000AU,NULL);
 /*@ assert returned_error: add_error == ERROR_INVALID_PARAMETER; */
}
/*@ ensures negative_post: \false; */
void addFalseNullInterface(void)
{
 (void)arpAddStaticEntry(NULL,0,NULL);
}
