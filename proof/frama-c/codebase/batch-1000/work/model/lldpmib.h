/* Declaration contracts used by WP for the MIB files. Eva runs the real bodies and checks these clauses on them. */
#include "core/net.h"
#include "core/socket.h"
#include "mibs/mib_common.h"
#include "encoding/oid.h"
#include "encoding/asn1.h"
#include "os.h"
#include "lldp/lldp.h"
#include "lldp/lldp_mgmt.h"
#include "mibs/lldp_mib_module.h"
#include "tlv_contracts.h"
/*@ requires \valid(pos) && \initialized(pos) && \valid(oid+(0..maxOidLen-1));
    terminates \true; exits \false;
    assigns oid[0..maxOidLen-1] \from oid[0..maxOidLen-1], index, *pos; assigns *pos \from *pos, index, maxOidLen; assigns \result \from indirect:*pos, indirect:index, indirect:maxOidLen; */
error_t mibEncodeIndex(uint8_t *oid, size_t maxOidLen, size_t *pos, uint_t index);
/*@ requires \valid(pos) && \initialized(pos) && \valid(oid+(0..maxOidLen-1)) && \valid_read(data+(0..dataLen-1));
    terminates \true; exits \false;
    assigns oid[0..maxOidLen-1] \from oid[0..maxOidLen-1], data[0..dataLen-1], *pos; assigns *pos \from *pos, data[0..dataLen-1], maxOidLen; assigns \result \from indirect:*pos, indirect:data[0..dataLen-1], indirect:maxOidLen; */
error_t mibEncodeOctetString(uint8_t *oid, size_t maxOidLen, size_t *pos, const uint8_t *data, size_t dataLen, bool_t implied);
/*@ requires \valid(pos) && \initialized(pos) && \valid(oid+(0..maxOidLen-1)); terminates \true; exits \false;
    assigns oid[0..maxOidLen-1] \from oid[0..maxOidLen-1], ipAddr, *pos; assigns *pos \from *pos, ipAddr, maxOidLen; assigns \result \from indirect:*pos, indirect:ipAddr, indirect:maxOidLen; */
error_t mibEncodeIpv4Addr(uint8_t *oid, size_t maxOidLen, size_t *pos, Ipv4Addr ipAddr);
/*@ requires \valid(pos) && \initialized(pos) && \valid(oid+(0..maxOidLen-1)); terminates \true; exits \false;
    assigns oid[0..maxOidLen-1] \from oid[0..maxOidLen-1], port, *pos; assigns *pos \from *pos, port, maxOidLen; assigns \result \from indirect:*pos, indirect:port, indirect:maxOidLen; */
error_t mibEncodePort(uint8_t *oid, size_t maxOidLen, size_t *pos, uint16_t port);
/*@ requires \valid_read(oid1+(0..oidLen1-1)) && \valid_read(oid2+(0..oidLen2-1)) && \initialized(oid1+(0..oidLen1-1)) && \initialized(oid2+(0..oidLen2-1));
    terminates \true; exits \false; assigns \result \from indirect:oid1[0..oidLen1-1], indirect:oid2[0..oidLen2-1]; */
int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2, size_t oidLen2);
/*@ predicate mibKey(MibObject *o, uint8_t *oid, integer len) = \valid_read(o) && \initialized(&o->oidLen) && o->oidLen<=MIB_MAX_OID_SIZE && \initialized(&o->name) && valid_read_string(o->name)
      && \initialized(&o->oid[0..o->oidLen-1]) && \valid_read(oid+(0..len-1)) && \initialized(oid+(0..len-1));
    predicate mibOctets(MibObject *o) = o->objClass==ASN1_CLASS_UNIVERSAL && (o->objType==ASN1_TYPE_OCTET_STRING || o->objType==ASN1_TYPE_OBJECT_IDENTIFIER);
    predicate mibOut(MibObject *o, MibVariant *v, size_t *n) = \valid(n) && \initialized(n) && \valid((uint8_t *)v+(0..*n-1)) && (!mibOctets(o) ==> *n>=4);
    predicate mibNext(uint8_t *next, size_t *n) = \valid(n) && \initialized(n) && \valid(next+(0..*n-1)) && \separated(n, next+(0..*n-1)); */
