// EVAX: -eva-split-return auto -eva-slevel-function snmpv3ProcessMessage:200
/* Any received message, any context and tables, any result of the parsing, security and PDU functions. */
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
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
Mib2Base mib2Base; SnmpMibBase snmpMibBase;
static SnmpAgentContext cx; static NetInterface nif;
static void text(SnmpUserEntry *e) { e->name[SNMP_MAX_USER_NAME_LEN] = 0; }
/* A received message: every pointer refers to the message buffer with its length, as the parsing functions set it. */
static void message(SnmpMessage *m)
{ m->version = Frama_C_interval(-2147483647 - 1, 2147483647); m->bufferLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->pos = m->buffer; m->length = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->community = (char_t *) m->buffer; m->communityLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE);
  m->msgFlags = Frama_C_interval(0, 255); m->msgAuthEngineId = m->buffer; m->msgAuthEngineIdLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->msgUserName = (char_t *) m->buffer; m->msgUserNameLen = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); m->requestId = Frama_C_interval(-2147483647 - 1, 2147483647); m->errorStatus = Frama_C_interval(-2147483647 - 1, 2147483647); m->msgAuthEngineBoots = Frama_C_interval(0, 2147483647); m->msgAuthEngineTime = Frama_C_interval(0, 2147483647); m->msgId = Frama_C_interval(0, 2147483647); }
static void any(void)
{ int i; UNK(cx.request.buffer); UNK(cx.response.buffer); message(&cx.request); message(&cx.response); UNK(cx.communityTable); UNK(cx.userTable); UNK(cx.user); UNK(cx.contextEngine); UNK(cx.contextName); UNK(cx.engineBoots); UNK(cx.engineTime); UNK(cx.salt); UNK(cx.privParameters); cx.requestId = Frama_C_interval(0, 2147483647); cx.msgId = Frama_C_interval(0, 2147483647); cx.contextEngineLen = Frama_C_interval(0, SNMP_MAX_CONTEXT_ENGINE_SIZE); cx.contextName[SNMP_MAX_CONTEXT_NAME_LEN] = 0; cx.versionMin = Frama_C_interval(0, 3); cx.versionMax = Frama_C_interval(0, 3); cx.interface = NDET ? NULL : &nif; UNK(nif.ipv4Context.addrList); UNK(cx.enterpriseOid); cx.enterpriseOidLen = Frama_C_interval(0, SNMP_MAX_OID_SIZE);
   }
#define M(f) error_t f(SnmpMessage *message) { int32_t v = message->version; message->length = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); return ANYERR; }
M(snmpWriteMessageHeader) M(snmpWriteScopedPdu) M(snmpWritePduHeader)
SnmpUserEntry *snmpFindUserEntry(SnmpAgentContext *context, const char_t *name, size_t length) { return NDET ? NULL : &cx.userTable[Frama_C_interval(0, SNMP_AGENT_MAX_USERS - 1)]; }
error_t snmpLocalizeKey(SnmpAuthProtocol authProtocol, const uint8_t *engineId, size_t engineIdLen, SnmpKey *key, SnmpKey *localizedKey) { UNK(*localizedKey); return ANYERR; }
error_t snmpEncryptData(const SnmpUserEntry *user, SnmpMessage *message, uint8_t *salt) { Frama_C_make_unknown((char *) salt, 8); return ANYERR; } error_t snmpAuthOutgoingMessage(const SnmpUserEntry *user, SnmpMessage *message) { return ANYERR; }
M(snmpParseMessageHeader) M(snmpParseCommunity) M(snmpParseGlobalData) M(snmpParseSecurityParameters) M(snmpParseScopedPdu)
void snmpInitMessage(SnmpMessage *message) { message->pos = NULL; message->length = 0; } void snmpRefreshEngineTime(SnmpAgentContext *context) { UNK(context->engineTime); UNK(context->engineBoots); }
SnmpUserEntry *snmpFindCommunityEntry(SnmpAgentContext *context, const char_t *community, size_t length) { return NDET ? NULL : &cx.communityTable[Frama_C_interval(0, SNMP_AGENT_MAX_COMMUNITIES - 1)]; }
/* snmpCheckSecurityParameters refuses a NULL user (ERROR_UNKNOWN_USER_NAME). */
error_t snmpCheckSecurityParameters(const SnmpUserEntry *user, SnmpMessage *message, const uint8_t *engineId, size_t engineIdLen) { if(user == NULL) return ERROR_UNKNOWN_USER_NAME; return ANYERR; }
error_t snmpAuthIncomingMessage(const SnmpUserEntry *user, SnmpMessage *message) { return ANYERR; } error_t snmpCheckEngineTime(SnmpAgentContext *context, SnmpMessage *message) { return ANYERR; } error_t snmpDecryptData(const SnmpUserEntry *user, SnmpMessage *message) { return ANYERR; }
#define P { context->response.msgFlags = Frama_C_interval(0, 255); context->response.length = Frama_C_interval(0, SNMP_MAX_MSG_SIZE); return ANYERR; }
error_t snmpProcessPdu(SnmpAgentContext *context) P error_t snmpFormatReportPdu(SnmpAgentContext *context, error_t errorIndication) P
int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2, size_t oidLen2) { return Frama_C_interval(-1, 1); }
void eva_main(void) { int i; UNK(mib2Base.snmpGroup); UNK(snmpMibBase.snmpGroup); //@ loop unroll 4;
   for(i = 0; i < 4; i++) { any(); snmpProcessMessage(&cx); any(); snmpv1ProcessMessage(&cx); any(); snmpv2cProcessMessage(&cx); any(); snmpv3ProcessMessage(&cx); } }
