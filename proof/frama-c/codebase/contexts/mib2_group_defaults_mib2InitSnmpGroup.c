#include "mibs/mib2_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(MIB2_SUPPORT==ENABLED,"Substantive MIB-II profile");
void proofEvaGeneratedEntry(void) {
 struct { uint32_t left;Mib2SnmpGroup group;uint32_t right; } box;
 uint32_t left=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX),right=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=left;box.right=right;
 mib2InitSnmpGroup(&box.group);
 /*@ assert fresh_defaults: box.group.snmpEnableAuthenTraps==MIB2_AUTHEN_TRAPS_DISABLED; */
 /*@ assert fresh_initialized: \initialized(&box.group.snmpEnableAuthenTraps); */
 /*@ assert untouched_unwritten: !\initialized(&box.group.snmpInPkts) && !\initialized(&box.group.snmpOutPkts) && !\initialized(&box.group.snmpInBadVersions) && !\initialized(&box.group.snmpInBadCommunityNames) && !\initialized(&box.group.snmpInBadCommunityUses) && !\initialized(&box.group.snmpInASNParseErrs) && !\initialized(&box.group.snmpInTooBigs) && !\initialized(&box.group.snmpInNoSuchNames) && !\initialized(&box.group.snmpInBadValues) && !\initialized(&box.group.snmpInReadOnlys) && !\initialized(&box.group.snmpInGenErrs) && !\initialized(&box.group.snmpInTotalReqVars) && !\initialized(&box.group.snmpInTotalSetVars) && !\initialized(&box.group.snmpInGetRequests) && !\initialized(&box.group.snmpInGetNexts) && !\initialized(&box.group.snmpInSetRequests) && !\initialized(&box.group.snmpInGetResponses) && !\initialized(&box.group.snmpInTraps) && !\initialized(&box.group.snmpOutTooBigs) && !\initialized(&box.group.snmpOutNoSuchNames) && !\initialized(&box.group.snmpOutBadValues) && !\initialized(&box.group.snmpOutGenErrs) && !\initialized(&box.group.snmpOutGetRequests) && !\initialized(&box.group.snmpOutGetNexts) && !\initialized(&box.group.snmpOutSetRequests) && !\initialized(&box.group.snmpOutGetResponses) && !\initialized(&box.group.snmpOutTraps); */
 /*@ assert fresh_guards: box.left==left && box.right==right; */
 uint32_t old_snmpInPkts=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInPkts=old_snmpInPkts;
 uint32_t old_snmpOutPkts=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutPkts=old_snmpOutPkts;
 uint32_t old_snmpInBadVersions=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInBadVersions=old_snmpInBadVersions;
 uint32_t old_snmpInBadCommunityNames=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInBadCommunityNames=old_snmpInBadCommunityNames;
 uint32_t old_snmpInBadCommunityUses=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInBadCommunityUses=old_snmpInBadCommunityUses;
 uint32_t old_snmpInASNParseErrs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInASNParseErrs=old_snmpInASNParseErrs;
 uint32_t old_snmpInTooBigs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInTooBigs=old_snmpInTooBigs;
 uint32_t old_snmpInNoSuchNames=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInNoSuchNames=old_snmpInNoSuchNames;
 uint32_t old_snmpInBadValues=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInBadValues=old_snmpInBadValues;
 uint32_t old_snmpInReadOnlys=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInReadOnlys=old_snmpInReadOnlys;
 uint32_t old_snmpInGenErrs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInGenErrs=old_snmpInGenErrs;
 uint32_t old_snmpInTotalReqVars=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInTotalReqVars=old_snmpInTotalReqVars;
 uint32_t old_snmpInTotalSetVars=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInTotalSetVars=old_snmpInTotalSetVars;
 uint32_t old_snmpInGetRequests=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInGetRequests=old_snmpInGetRequests;
 uint32_t old_snmpInGetNexts=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInGetNexts=old_snmpInGetNexts;
 uint32_t old_snmpInSetRequests=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInSetRequests=old_snmpInSetRequests;
 uint32_t old_snmpInGetResponses=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInGetResponses=old_snmpInGetResponses;
 uint32_t old_snmpInTraps=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpInTraps=old_snmpInTraps;
 uint32_t old_snmpOutTooBigs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutTooBigs=old_snmpOutTooBigs;
 uint32_t old_snmpOutNoSuchNames=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutNoSuchNames=old_snmpOutNoSuchNames;
 uint32_t old_snmpOutBadValues=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutBadValues=old_snmpOutBadValues;
 uint32_t old_snmpOutGenErrs=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutGenErrs=old_snmpOutGenErrs;
 uint32_t old_snmpOutGetRequests=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutGetRequests=old_snmpOutGetRequests;
 uint32_t old_snmpOutGetNexts=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutGetNexts=old_snmpOutGetNexts;
 uint32_t old_snmpOutSetRequests=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutSetRequests=old_snmpOutSetRequests;
 uint32_t old_snmpOutGetResponses=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutGetResponses=old_snmpOutGetResponses;
 uint32_t old_snmpOutTraps=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.snmpOutTraps=old_snmpOutTraps;
 box.group.snmpEnableAuthenTraps=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 mib2InitSnmpGroup(&box.group);
 /*@ assert reset_defaults: box.group.snmpEnableAuthenTraps==MIB2_AUTHEN_TRAPS_DISABLED; */
 /*@ assert counters_frame: box.group.snmpInPkts==old_snmpInPkts && box.group.snmpOutPkts==old_snmpOutPkts && box.group.snmpInBadVersions==old_snmpInBadVersions && box.group.snmpInBadCommunityNames==old_snmpInBadCommunityNames && box.group.snmpInBadCommunityUses==old_snmpInBadCommunityUses && box.group.snmpInASNParseErrs==old_snmpInASNParseErrs && box.group.snmpInTooBigs==old_snmpInTooBigs && box.group.snmpInNoSuchNames==old_snmpInNoSuchNames && box.group.snmpInBadValues==old_snmpInBadValues && box.group.snmpInReadOnlys==old_snmpInReadOnlys && box.group.snmpInGenErrs==old_snmpInGenErrs && box.group.snmpInTotalReqVars==old_snmpInTotalReqVars && box.group.snmpInTotalSetVars==old_snmpInTotalSetVars && box.group.snmpInGetRequests==old_snmpInGetRequests && box.group.snmpInGetNexts==old_snmpInGetNexts && box.group.snmpInSetRequests==old_snmpInSetRequests && box.group.snmpInGetResponses==old_snmpInGetResponses && box.group.snmpInTraps==old_snmpInTraps && box.group.snmpOutTooBigs==old_snmpOutTooBigs && box.group.snmpOutNoSuchNames==old_snmpOutNoSuchNames && box.group.snmpOutBadValues==old_snmpOutBadValues && box.group.snmpOutGenErrs==old_snmpOutGenErrs && box.group.snmpOutGetRequests==old_snmpOutGetRequests && box.group.snmpOutGetNexts==old_snmpOutGetNexts && box.group.snmpOutSetRequests==old_snmpOutSetRequests && box.group.snmpOutGetResponses==old_snmpOutGetResponses && box.group.snmpOutTraps==old_snmpOutTraps; */
 /*@ assert reset_guards: box.left==left && box.right==right; */
 mib2InitSnmpGroup(&box.group);
 /*@ assert repeat_defaults: box.group.snmpEnableAuthenTraps==MIB2_AUTHEN_TRAPS_DISABLED; */
 /*@ assert repeat_counters_frame: box.group.snmpInPkts==old_snmpInPkts && box.group.snmpOutPkts==old_snmpOutPkts && box.group.snmpInBadVersions==old_snmpInBadVersions && box.group.snmpInBadCommunityNames==old_snmpInBadCommunityNames && box.group.snmpInBadCommunityUses==old_snmpInBadCommunityUses && box.group.snmpInASNParseErrs==old_snmpInASNParseErrs && box.group.snmpInTooBigs==old_snmpInTooBigs && box.group.snmpInNoSuchNames==old_snmpInNoSuchNames && box.group.snmpInBadValues==old_snmpInBadValues && box.group.snmpInReadOnlys==old_snmpInReadOnlys && box.group.snmpInGenErrs==old_snmpInGenErrs && box.group.snmpInTotalReqVars==old_snmpInTotalReqVars && box.group.snmpInTotalSetVars==old_snmpInTotalSetVars && box.group.snmpInGetRequests==old_snmpInGetRequests && box.group.snmpInGetNexts==old_snmpInGetNexts && box.group.snmpInSetRequests==old_snmpInSetRequests && box.group.snmpInGetResponses==old_snmpInGetResponses && box.group.snmpInTraps==old_snmpInTraps && box.group.snmpOutTooBigs==old_snmpOutTooBigs && box.group.snmpOutNoSuchNames==old_snmpOutNoSuchNames && box.group.snmpOutBadValues==old_snmpOutBadValues && box.group.snmpOutGenErrs==old_snmpOutGenErrs && box.group.snmpOutGetRequests==old_snmpOutGetRequests && box.group.snmpOutGetNexts==old_snmpOutGetNexts && box.group.snmpOutSetRequests==old_snmpOutSetRequests && box.group.snmpOutGetResponses==old_snmpOutGetResponses && box.group.snmpOutTraps==old_snmpOutTraps; */
 /*@ assert repeat_guards: box.left==left && box.right==right; */
}
