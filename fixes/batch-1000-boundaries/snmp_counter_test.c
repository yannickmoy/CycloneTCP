#include <stdio.h>
#include <stdlib.h>
#include "core/net.h"
#include "snmp/snmp_agent.h"
#include "snmp/snmp_agent_object.h"
#include "encoding/asn1.h"
#include "encoding/oid.h"
/* A GetRequest whose previous variables leave exactly 4 bytes in the response; the next object is a Counter32 above 2^31. */
static error_t get(const MibObject *o, const uint8_t *oid, size_t l, MibVariant *v, size_t *n) { v->counter32 = 0xFFFFFFFF; return NO_ERROR; }
int main(void)
{
   static MibObject o = {"counter", {1, 2, 3}, 3, ASN1_CLASS_APPLICATION, MIB_TYPE_COUNTER32, MIB_ACCESS_READ_ONLY, NULL, NULL, 4, NULL, get, NULL}; static MibModule m = {"m", {1}, 1, &o, 1};
   SnmpAgentContext *c = calloc(1, sizeof(*c)); SnmpVarBind v; const uint8_t oid[4] = {1, 2, 3, 0}; error_t e; uint8_t *after = (uint8_t *) &c->response + sizeof(c->response.buffer); *after = 0xEE; c->mibTable[0] = &m; v.oid = oid; v.oidLen = 4;
   c->response.varBindList = c->response.buffer + 40; c->response.varBindListMaxLen = SNMP_MAX_MSG_SIZE - SNMP_MSG_ENCRYPTION_OVERHEAD - 40; c->response.varBindListLen = c->response.varBindListMaxLen - 4;
   e = snmpGetObjectValue(c, &c->request, &v); printf("error %d; byte after the %zu byte buffer: %02X (EE expected)\n", e, sizeof(c->response.buffer), *after); printf("overhead %d, v3 %d\n", SNMP_MSG_ENCRYPTION_OVERHEAD, SNMP_V3_SUPPORT); return 0;
}
