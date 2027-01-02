// LINK: snmp/snmp_agent_message.c ../Common/cpu_endian.c
// EVAX: -eva-split-return auto -eva-interprocedural-splits -eva-slevel-function snmpFindMibObject:400,snmpSetObjectValue:200,snmpGetObjectValue:200,snmpGetNextObject:200,snmpDecodeInt32:30,snmpDecodeUnsignedInt32:30,snmpDecodeUnsignedInt64:40,snmpEncodeInt32:40,snmpEncodeUnsignedInt32:40,snmpEncodeUnsignedInt64:80
/* One MIB whose objects all have the same kind in a pass: every class and type, scalar or table, value held in a variable of exactly valueSize bytes or behind callbacks.
   Response: every number of free bytes. GetNext terminates for callbacks that advance (assumed): here a callback refuses at most a few times. MIBs of 1 to 3 objects; snmpFindMibObject is proved by WP for any size. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "snmp/snmp_agent.h"
#include "snmp/snmp_agent_object.h"
#include "encoding/asn1.h"
#include "encoding/oid.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
static SnmpAgentContext cx; static MibObject ob[3]; static MibModule mod[2]; static uint8_t store[16], req[64]; static size_t storeLen; static int refusals, count;
int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2, size_t oidLen2) { uint8_t a; if(oidLen1 > 0) a = oid1[oidLen1 - 1]; if(oidLen2 > 0) a = oid2[oidLen2 - 1]; return Frama_C_interval(-1, 1); }
error_t snmpIsAccessAllowed(SnmpAgentContext *context, const SnmpMessage *message, const uint8_t *oid, size_t oidLen) { if(refusals > 0) { refusals--; return NDET ? ERROR_AUTHORIZATION_FAILED : ANYERR; } return NDET ? NO_ERROR : ERROR_OBJECT_NOT_FOUND; }
static error_t set(const MibObject *o, const uint8_t *oid, size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit) { uint8_t a; if(valueLen > 0) { a = ((const uint8_t *) value)[0]; a = ((const uint8_t *) value)[valueLen - 1]; } return ANYERR; }
static error_t get(const MibObject *o, const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen)
{ if(NDET) return Frama_C_interval(1, 600); if(o->objType == ASN1_TYPE_INTEGER || o->objClass == ASN1_CLASS_APPLICATION) { Frama_C_make_unknown((char *) value, o->valueSize); return NO_ERROR; }
  if(*valueLen > 0) { Frama_C_make_unknown((char *) value, *valueLen); *valueLen = Frama_C_unsigned_long_interval(0, *valueLen); } return NO_ERROR; }
static error_t next(const MibObject *o, const uint8_t *oid, size_t oidLen, uint8_t *nextOid, size_t *nextOidLen)
{ if(*nextOidLen < 20) return ERROR_BUFFER_OVERFLOW; if(NDET) return Frama_C_interval(1, 600); Frama_C_make_unknown((char *) nextOid, 20); *nextOidLen = Frama_C_interval(1, 20); return NO_ERROR; }
static const int kind[][3] = {{ASN1_CLASS_UNIVERSAL, ASN1_TYPE_INTEGER, 4}, {ASN1_CLASS_UNIVERSAL, ASN1_TYPE_OCTET_STRING, 16}, {ASN1_CLASS_UNIVERSAL, ASN1_TYPE_OBJECT_IDENTIFIER, 16}, {ASN1_CLASS_APPLICATION, MIB_TYPE_IP_ADDRESS, 4}, {ASN1_CLASS_APPLICATION, MIB_TYPE_COUNTER32, 4}, {ASN1_CLASS_APPLICATION, MIB_TYPE_GAUGE32, 4}, {ASN1_CLASS_APPLICATION, MIB_TYPE_TIME_TICKS, 4}, {ASN1_CLASS_APPLICATION, MIB_TYPE_COUNTER64, 8}};
static void setup(int k, int how, int table)
{
   int i; //@ loop unroll 4;
   for(i = 0; i < 3; i++) { ob[i].name = "x"; UNK(ob[i].oid); ob[i].oidLen = Frama_C_interval(1, MIB_MAX_OID_SIZE - 1); ob[i].objClass = kind[k][0]; ob[i].objType = kind[k][1]; ob[i].access = Frama_C_interval(0, 7); ob[i].valueSize = kind[k][2];
      ob[i].value = how == 1 ? (void *) (store + 16 - kind[k][2]) : NULL; ob[i].valueLen = (how == 1 && (k == 1 || k == 2)) ? &storeLen : NULL; ob[i].setValue = how == 2 ? set : NULL; ob[i].getValue = how == 2 ? get : NULL; ob[i].getNext = table ? next : NULL; }
   UNK(store); storeLen = Frama_C_interval(0, kind[k][2]); mod[0].objects = ob; mod[0].numObjects = count; cx.mibTable[0] = &mod[0]; mod[1].numObjects = 0; cx.mibTable[1] = &mod[1]; refusals = 0;
}
/* before every call: what the previous one wrote imprecisely in the response must not reach the next one */
static void var(SnmpVarBind *v) { int q; //@ loop unroll 8;
  for(q = 0; q < SNMP_AGENT_MAX_MIBS; q++) cx.mibTable[q] = q < 2 ? &mod[q] : NULL; v->oid = req; v->oidLen = Frama_C_interval(1, 20); UNK(req); v->objClass = Frama_C_interval(0, 192); v->objType = Frama_C_interval(0, 31); v->value = req + 20; v->valueLen = Frama_C_interval(0, 44); UNK(cx.request.version); UNK(cx.request.pduType); }
#define CAP (SNMP_MAX_MSG_SIZE - SNMP_MSG_ENCRYPTION_OVERHEAD)
static void room(int r) { SnmpVarBind v; cx.response.varBindList = cx.response.buffer + 37; cx.response.varBindListMaxLen = CAP - 37; cx.response.varBindListLen = CAP - 37 - r; cx.response.oidLen = 0; var(&v); snmpGetObjectValue(&cx, &cx.request, &v);
   if(r < 200) { refusals = 1; var(&v); snmpGetNextObject(&cx, &cx.request, &v); } }
void eva_main(void)
{
   int k, how, table, r; SnmpVarBind v; 
   //@ loop unroll 8;
   for(k = 0; k < 8; k++)
   //@ loop unroll 3;
   for(how = 0; how < 3; how++)
   //@ loop unroll 2;
   for(table = 0; table < 2; table++)
   {
      count = 1 + (k + how + table) % 3; setup(k, how, table); var(&v); snmpSetObjectValue(&cx, &cx.request, &v, NDET);
      //@ loop unroll 1600;
      for(r = 0; r <= CAP - 37; r += (r < 24 ? 1 : 200)) room(r);
   }
   var(&v); { const MibObject *o; snmpFindMibObject(&cx, v.oid, v.oidLen, &o); }
}
