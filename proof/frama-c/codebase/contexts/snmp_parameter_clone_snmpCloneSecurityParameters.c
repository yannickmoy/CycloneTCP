#include "snmp/snmp_agent_usm.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(SNMP_AGENT_SUPPORT==ENABLED && SNMP_V3_SUPPORT==ENABLED && SNMP_MAX_KEY_SIZE==64,"Reviewed active profile");
_Static_assert(sizeof(SnmpAccess)==4 && (SnmpAccess)-1>0,"Reviewed enum representation");
_Static_assert(sizeof(SnmpAuthProtocol)==4 && (SnmpAuthProtocol)-1>0,"Reviewed enum representation");
_Static_assert(sizeof(SnmpPrivProtocol)==4 && (SnmpPrivProtocol)-1>0,"Reviewed enum representation");
static SnmpKey proof_input_rawAuthKey;
static SnmpKey proof_input_localizedAuthKey;
static SnmpKey proof_input_rawPrivKey;
static SnmpKey proof_input_localizedPrivKey;
void proofEvaGeneratedEntry(void) {
 SnmpUserEntry source,dest;
 SnmpAccess old_mode=(SnmpAccess)Frama_C_unsigned_long_long_interval(0,UINT_MAX);source.mode=old_mode;
 SnmpAuthProtocol old_authProtocol=(SnmpAuthProtocol)Frama_C_unsigned_long_long_interval(0,UINT_MAX);source.authProtocol=old_authProtocol;
 SnmpPrivProtocol old_privProtocol=(SnmpPrivProtocol)Frama_C_unsigned_long_long_interval(0,UINT_MAX);source.privProtocol=old_privProtocol;
 source.rawAuthKey=proof_input_rawAuthKey;
 source.localizedAuthKey=proof_input_localizedAuthKey;
 source.rawPrivKey=proof_input_rawPrivKey;
 source.localizedPrivKey=proof_input_localizedPrivKey;
 snmpCloneSecurityParameters(&dest,&source);
 /*@ assert copied_fields: dest.mode==source.mode && dest.authProtocol==source.authProtocol && dest.rawAuthKey==source.rawAuthKey && dest.localizedAuthKey==source.localizedAuthKey && dest.privProtocol==source.privProtocol && dest.rawPrivKey==source.rawPrivKey && dest.localizedPrivKey==source.localizedPrivKey; */
 /*@ assert output_initialized: \initialized(&dest.mode) && \initialized(&dest.authProtocol) && \initialized(&dest.rawAuthKey) && \initialized(&dest.localizedAuthKey) && \initialized(&dest.privProtocol) && \initialized(&dest.rawPrivKey) && \initialized(&dest.localizedPrivKey); */
 /*@ assert source_scalar_frame: source.mode==old_mode && source.authProtocol==old_authProtocol && source.privProtocol==old_privProtocol; */
 /*@ assert status_unwritten: !\initialized(&dest.status); */
 /*@ assert name_unwritten: !\initialized(&dest.name[0]); */
 /*@ assert public_value_unwritten: !\initialized(&dest.publicValue[0]) && !\initialized(&dest.publicValueLen); */
 /*@ assert source_extras_unwritten: !\initialized(&source.status) && !\initialized(&source.name[0]) && !\initialized(&source.publicValueLen); */
 SnmpKey saved_rawAuthKey=dest.rawAuthKey;
 SnmpKey saved_localizedAuthKey=dest.localizedAuthKey;
 SnmpKey saved_rawPrivKey=dest.rawPrivKey;
 SnmpKey saved_localizedPrivKey=dest.localizedPrivKey;
 SnmpAccess saved_mode=dest.mode;
 SnmpAuthProtocol saved_authProtocol=dest.authProtocol;
 SnmpPrivProtocol saved_privProtocol=dest.privProtocol;
 snmpCloneSecurityParameters(&dest,&dest);
 /*@ assert self_copy: dest.mode==saved_mode && dest.authProtocol==saved_authProtocol && dest.rawAuthKey==saved_rawAuthKey && dest.localizedAuthKey==saved_localizedAuthKey && dest.privProtocol==saved_privProtocol && dest.rawPrivKey==saved_rawPrivKey && dest.localizedPrivKey==saved_localizedPrivKey; */
 /*@ assert self_initialized: \initialized(&dest.mode) && \initialized(&dest.authProtocol) && \initialized(&dest.rawAuthKey) && \initialized(&dest.localizedAuthKey) && \initialized(&dest.privProtocol) && \initialized(&dest.rawPrivKey) && \initialized(&dest.localizedPrivKey); */
 /*@ assert self_frame: !\initialized(&dest.status) && !\initialized(&dest.name[0]) && !\initialized(&dest.publicValueLen); */
}
