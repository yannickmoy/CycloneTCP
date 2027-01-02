/* Linked Eva context for the search loops: one port, index 1, real lldp_tlv.c bodies, any packet
   bytes and length, any field values. All bytes of the port entry are initialized, as lldpInit leaves them. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_ext_dot1.h"
extern volatile int lldpAny;
static uint8_t bytes[300];
static char_t name[40];
static void setup(LldpAgentContext *c, LldpPortEntry *p)
{
   size_t n = (size_t) lldpAny;
   /* lldpInit clears the whole port table, so every port byte is initialized */
   Frama_C_make_unknown((char *) p, sizeof(*p));
   if(n > sizeof(p->txInfo.data)) n = 0;
   p->txInfo.length = n;
   c->numPorts = 1;
   c->ports = p;
   Frama_C_make_unknown((char *) bytes, sizeof(bytes));
   Frama_C_make_unknown(name, sizeof(name) - 1);
   name[39] = 0;
}
void ppvidEntry(void)
{
   LldpAgentContext agent;
   LldpPortEntry port;
   size_t n = (size_t) lldpAny;
   if(n > sizeof(bytes)) return;
   setup(&agent, &port);
   lldpDot1SetLocalPortProtoVlanId(&agent, 1, (uint8_t) lldpAny, (uint16_t) lldpAny);
}
void nameEntry(void)
{
   LldpAgentContext agent;
   LldpPortEntry port;
   size_t n = (size_t) lldpAny;
   if(n > sizeof(bytes)) return;
   setup(&agent, &port);
   lldpDot1SetLocalVlanName(&agent, 1, (uint16_t) lldpAny, name);
}
void protoEntry(void)   /* port 1 of a table of 3 */
{
   LldpAgentContext agent;
   LldpPortEntry table[3];
   size_t n = (size_t) lldpAny;
   if(n > sizeof(bytes)) return;
   Frama_C_make_unknown((char *) table, sizeof(table));
   setup(&agent, &table[0]);
   lldpDot1SetLocalProtocolId(&agent, 1, bytes, n);
}
#include "lldp/lldp_tlv.c"
