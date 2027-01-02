/* The SNMP dispatcher's calls on the real object table lldpMibObjects: any instance suffix, any LLDP tables (two ports, two
   neighbors, arbitrary data units), and for variable-length objects an output buffer that ends exactly at its length. */
// LINK: mibs/lldp_mib_module.c mibs/mib_common.c lldp/lldp_mgmt.c lldp/lldp_tlv.c ../CycloneCRYPTO/encoding/oid.c ../Common/cpu_endian.c
#include <__fc_builtin.h>
#include "@WORK@/ctx/strcmp.h"
static LldpAgentContext agent; static LldpPortEntry ports[2]; static LldpNeighborEntry nb[2];
static uint8_t key[MIB_MAX_OID_SIZE + 8], out[600]; static MibVariant setv[40];
static void unit(LldpDataUnit *u) { Frama_C_make_unknown((char *) u->data, sizeof(u->data)); u->length = Frama_C_interval(0, sizeof(u->data)); u->pos = 0; }
static void tables(void)
{
   Frama_C_make_unknown((char *) &agent, sizeof(agent)); Frama_C_make_unknown((char *) ports, sizeof(ports)); Frama_C_make_unknown((char *) nb, sizeof(nb));
   agent.numPorts = 2; agent.ports = ports; agent.numNeighbors = 2; agent.neighbors = nb; unit(&agent.txInfo); unit(&ports[0].txInfo); unit(&ports[1].txInfo); unit(&nb[0].rxInfo); unit(&nb[1].rxInfo);
}
static void get(const MibObject *o, size_t n, size_t avail)
{
   MibVariant *v = (MibVariant *) (out + sizeof(out) - avail); size_t m = avail;
   Frama_C_make_unknown((char *) out, sizeof(out));
   if(o->getValue != NULL) o->getValue(o, key, n, v, &m);
   m = avail; if(o->getNext != NULL) o->getNext(o, key, n, out + sizeof(out) - avail, &m);
}
static void object(const MibObject *o)
{
   size_t n = o->oidLen + Frama_C_interval(0, 8); size_t i; int text = o->objClass == ASN1_CLASS_UNIVERSAL && (o->objType == ASN1_TYPE_OCTET_STRING || o->objType == ASN1_TYPE_OBJECT_IDENTIFIER);
   Frama_C_make_unknown((char *) key, sizeof(key));
   if(text) { get(o, n, 0); get(o, n, 1); get(o, n, 2); get(o, n, 600); }
   else { get(o, n, 4); get(o, n, 600); }
   if(o->setValue != NULL)
   {
      Frama_C_make_unknown((char *) setv, sizeof(setv));
      o->setValue(o, key, n, setv, text ? Frama_C_interval(0, sizeof(setv)) : 4, Frama_C_interval(0, 1));
   }
}
void eva_main(void)
{
   int i, c;
   //@ loop unroll 2;
   for(c = 0; c < 2; c++)
   {
      //@ loop unroll 80;
      for(i = 0; i < lldpMibModule.numObjects; i++) { const MibObject *o = &lldpMibModule.objects[i]; if(SELECT(i, o)) { tables(); lldpMibBase.lldpAgentContext = c ? &agent : NULL; object(o); } }
   }
}
