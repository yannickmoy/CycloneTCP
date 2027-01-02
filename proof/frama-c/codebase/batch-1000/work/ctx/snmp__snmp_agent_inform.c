// LINK: snmp/snmp_agent_message.c ../CycloneCRYPTO/encoding/asn1.c ../Common/cpu_endian.c
/* As for traps, plus a GetResponse or Report with any contents. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "snmp/snmp_agent.h"
#include "snmp/snmp_agent_dispatch.h"
#include "snmp/snmp_agent_pdu.h"
#include "snmp/snmp_agent_misc.h"
#include "snmp/snmp_agent_inform.h"
#include "snmp/snmp_agent_trap.h"
#include "mibs/mib2_module.h"
#include "mibs/snmp_mib_module.h"
#include "encoding/oid.h"
#include "@WORK@/ctx/strlen.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
Mib2Base mib2Base;
static SnmpAgentContext cx; static NetInterface nif;
static void text(SnmpUserEntry *e) { e->name[SNMP_MAX_USER_NAME_LEN] = 0; }
/* A received message: every pointer refers to the message buffer with its length, as the parsing functions set it. */
static void message(SnmpMessage *m)
{ m->version = Frama_C_interval(-2147483647 - 1, 2147483647); m->bufferLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->pos = m->buffer; m->length = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->community = (char_t *) m->buffer; m->communityLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE);
  m->msgFlags = Frama_C_interval(0, 255); m->msgAuthEngineId = m->buffer; m->msgAuthEngineIdLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->msgUserName = (char_t *) m->buffer; m->msgUserNameLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->requestId = Frama_C_interval(-2147483647 - 1, 2147483647); m->errorStatus = Frama_C_interval(-2147483647 - 1, 2147483647); m->msgAuthEngineBoots = Frama_C_interval(0, 2147483647); m->msgAuthEngineTime = Frama_C_interval(0, 2147483647); m->msgId = Frama_C_interval(0, 2147483647); }
static void any(void)
{ int i; UNK(cx.request.buffer); UNK(cx.response.buffer); message(&cx.request); message(&cx.response); UNK(cx.communityTable); UNK(cx.userTable); UNK(cx.user); UNK(cx.contextEngine); UNK(cx.contextName); UNK(cx.engineBoots); UNK(cx.engineTime); UNK(cx.salt); UNK(cx.privParameters); cx.requestId = Frama_C_interval(0, 2147483647); cx.msgId = Frama_C_interval(0, 2147483647); cx.contextEngineLen = Frama_C_interval(0, SNMP_MAX_CONTEXT_ENGINE_SIZE); cx.contextName[SNMP_MAX_CONTEXT_NAME_LEN] = 0; cx.versionMin = Frama_C_interval(0, 3); cx.versionMax = Frama_C_interval(0, 3); cx.interface = NDET ? NULL : &nif; UNK(nif.ipv4Context.addrList); UNK(cx.enterpriseOid); cx.enterpriseOidLen = Frama_C_interval(0, SNMP_MAX_OID_SIZE);
  cx.informState = Frama_C_interval(0, 3); UNK(cx.informContextEngine); cx.informContextEngineLen = Frama_C_interval(0, SNMP_MAX_CONTEXT_ENGINE_SIZE); UNK(cx.informRequestId); UNK(cx.informMsgId); UNK(cx.informEngineBoots); UNK(cx.informEngineTime); UNK(cx.informEvent); }
#define M(f) error_t f(SnmpMessage *message) { int32_t v = message->version; message->length = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); return ANYERR; }
M(snmpWriteMessageHeader) M(snmpWriteScopedPdu) M(snmpWritePduHeader)
SnmpUserEntry *snmpFindUserEntry(SnmpAgentContext *context, const char_t *name, size_t length) { return NDET ? NULL : &cx.userTable[Frama_C_interval(0, SNMP_AGENT_MAX_USERS - 1)]; }
error_t snmpLocalizeKey(SnmpAuthProtocol authProtocol, const uint8_t *engineId, size_t engineIdLen, SnmpKey *key, SnmpKey *localizedKey) { UNK(*localizedKey); return ANYERR; }
error_t snmpEncryptData(const SnmpUserEntry *user, SnmpMessage *message, uint8_t *salt) { Frama_C_make_unknown((char *) salt, 8); return ANYERR; } error_t snmpAuthOutgoingMessage(const SnmpUserEntry *user, SnmpMessage *message) { return ANYERR; }
size_t snmpGetMacLength(SnmpAuthProtocol authProtocol) { return Frama_C_interval(0, 48); }
error_t snmpWriteTrapVarBindingList(SnmpAgentContext *context, uint_t genericTrapType, uint_t specificTrapCode, const SnmpTrapObject *objectList, uint_t objectListSize) { context->response.varBindListLen = Frama_C_interval(0, context->response.varBindListMaxLen); return ANYERR; }
static char_t name[SNMP_MAX_USER_NAME_LEN + 1]; static SnmpTrapObject objs[2];
void osSetEvent(OsEvent *event) { }
void eva_main(void) { int i, v; UNK(mib2Base.snmpGroup); UNK(name); name[SNMP_MAX_USER_NAME_LEN] = 0; //@ loop unroll 4;
   for(i = 0; i < 4; i++) { any(); v = i == 2 ? Frama_C_interval(-2147483647 - 1, 2147483647) : i == 3 ? 3 : i; snmpFormatInformRequestMessage(&cx, v, name, Frama_C_interval(-2147483647 - 1, 2147483647), Frama_C_interval(-2147483647 - 1, 2147483647), objs, 2); any(); v = i == 2 ? Frama_C_interval(-2147483647 - 1, 2147483647) : i == 3 ? 3 : i; snmpFormatInformRequestPdu(&cx, v, name, Frama_C_interval(-2147483647 - 1, 2147483647), Frama_C_interval(-2147483647 - 1, 2147483647), objs, 2); any(); v = i == 2 ? Frama_C_interval(-2147483647 - 1, 2147483647) : i == 3 ? 3 : i; snmpFormatGetRequestMessage(&cx, v); any(); v = i == 2 ? Frama_C_interval(-2147483647 - 1, 2147483647) : i == 3 ? 3 : i; snmpFormatGetRequestPdu(&cx, v); any(); snmpProcessGetResponsePdu(&cx); any(); snmpProcessReportPdu(&cx); } }
