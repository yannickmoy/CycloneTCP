/* Eva entry for the management lookups, with the real TLV code linked in: one packet of any length
   and contents (agent, one port, neighbor), any arguments, outputs possibly NULL where allowed. */
#include "core/net.h"
#include <__fc_builtin.h>
#include "lldp/lldp.h"
#include "lldp/lldp_mgmt.h"
extern volatile int lldpAny;
static uint8_t addr[40];
#define OPT(x) (lldpAny ? (x) : NULL)
static void unit(LldpDataUnit *u)
{
   size_t n = (size_t) lldpAny;
   Frama_C_make_unknown((char *) u->data, sizeof(u->data));
   if(n > sizeof(u->data)) n = 0;
   u->length = n;
}
void mgmtEntry(int which)
{
   LldpAgentContext agent; LldpPortEntry port; LldpNeighborEntry neighbor;
   const uint8_t *p, *q; const char_t *s; size_t n, m; uint32_t w; uint16_t a, b;
   LldpChassisIdSubtype cs; LldpPortIdSubtype ps; LldpMgmtAddrSubtype ms; LldpIfNumSubtype is;
   uint_t i = (uint_t) lldpAny; size_t len = (size_t) lldpAny;
   LldpAgentContext *c = OPT(&agent); LldpNeighborEntry *e = OPT(&neighbor);
   /* lldpInit clears all three tables, so every byte is initialized */
   Frama_C_make_unknown((char *) &agent, sizeof(agent)); Frama_C_make_unknown((char *) &port, sizeof(port));
   Frama_C_make_unknown((char *) &neighbor, sizeof(neighbor));
   agent.numPorts = 1; agent.ports = &port; agent.mgmtAddrMap = (uint32_t) lldpAny;
   Frama_C_make_unknown((char *) addr, sizeof(addr));
   if(which < 9) { if(which == 1 || which == 2) unit(&port.txInfo); else unit(&agent.txInfo); }
   else unit(&neighbor.rxInfo);
   switch(which)
   {
   case 0: lldpMgmtGetLocalChassisId(c, OPT(&cs), OPT(&p), OPT(&n)); break;
   case 1: lldpMgmtGetLocalPortId(c, i, OPT(&ps), OPT(&p), OPT(&n)); break;
   case 2: lldpMgmtGetLocalPortDesc(c, i, OPT(&s), OPT(&n)); break;
   case 3: lldpMgmtGetLocalSysName(c, OPT(&s), OPT(&n)); break;
   case 4: lldpMgmtGetLocalSysDesc(c, OPT(&s), OPT(&n)); break;
   case 5: lldpMgmtGetLocalSysCap(c, OPT(&a), OPT(&b)); break;
   case 6: lldpMgmtFindLocalMgmtAddr(&agent, (uint8_t) lldpAny, addr, len); break;
   case 7: lldpMgmtGetLocalMgmtAddr(c, i, OPT(&ms), OPT(&p), OPT(&n), OPT(&is), OPT(&w), OPT(&q), OPT(&m)); break;
   case 8: lldpMgmtLock(&agent); lldpMgmtUnlock(&agent); break;
   case 9: lldpMgmtGetRemoteChassisId(e, OPT(&cs), OPT(&p), OPT(&n)); break;
   case 10: lldpMgmtGetRemotePortId(e, OPT(&ps), OPT(&p), OPT(&n)); break;
   case 11: lldpMgmtGetRemotePortDesc(e, OPT(&s), OPT(&n)); break;
   case 12: lldpMgmtGetRemoteSysName(e, OPT(&s), OPT(&n)); break;
   case 13: lldpMgmtGetRemoteSysDesc(e, OPT(&s), OPT(&n)); break;
   case 14: lldpMgmtGetRemoteSysCap(e, OPT(&a), OPT(&b)); break;
   case 15: lldpMgmtFindRemoteMgmtAddr(&neighbor, (uint8_t) lldpAny, addr, len); break;
   case 16: lldpMgmtGetRemoteMgmtAddr(e, i, OPT(&ms), OPT(&p), OPT(&n), OPT(&is), OPT(&w), OPT(&q), OPT(&m)); break;
   case 17: lldpMgmtGetRemoteUnknownTlv(&neighbor, (uint8_t) lldpAny, i, &p, &n); break;
   default: lldpMgmtGetRemoteOrgDefInfo(&neighbor, (uint32_t) lldpAny, (uint8_t) lldpAny, i, &p, &n);
   }
}
void mgmtA(void) { mgmtEntry(0); mgmtEntry(1); mgmtEntry(2); mgmtEntry(3); mgmtEntry(4); mgmtEntry(5); mgmtEntry(8); }
void mgmtB(void) { mgmtEntry(7); }
void mgmtC(void) { int k = lldpAny; if(k >= 9 && k <= 14) mgmtEntry(k); else if(k == 17 || k == 18) mgmtEntry(k); }
void mgmtD(void) { mgmtEntry(16); }
/* Address searches: for each length 1..30 the address buffer has exactly that size (it ends at its last byte); length 0
   comes with one readable byte; longer requests are one range and get no readable buffer, which the contract allows. */
static void search(int remote)
{
   LldpAgentContext agent; LldpNeighborEntry table[2]; const uint8_t *given; size_t len;
   Frama_C_make_unknown((char *) &agent, sizeof(agent)); Frama_C_make_unknown((char *) table, sizeof(table));
   unit(&agent.txInfo); unit(&table[0].rxInfo); Frama_C_make_unknown((char *) addr, sizeof(addr));
   //@ loop unroll 40;
   for(len = 0; len <= LLDP_MAX_MGMT_ADDR_LEN; len++)
   {
      size_t n = len;
      given = addr + (sizeof(addr) - (len ? len : 1));
      if(len == LLDP_MAX_MGMT_ADDR_LEN) { n = (size_t) Frama_C_unsigned_long_interval(LLDP_MAX_MGMT_ADDR_LEN, (size_t) -1); given = NULL; }
      if(remote) lldpMgmtFindRemoteMgmtAddr(&table[0], (uint8_t) lldpAny, given, n);
      else lldpMgmtFindLocalMgmtAddr(&agent, (uint8_t) lldpAny, given, n);
   }
}
void searchLocal(void) { search(0); }
void searchRemote(void) { search(1); }
#include "lldp/lldp_tlv.c"
