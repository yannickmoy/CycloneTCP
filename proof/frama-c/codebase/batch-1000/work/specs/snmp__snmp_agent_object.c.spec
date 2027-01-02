@@ contract snmpFindMibObject
requires \valid(context) && \valid(object) && oidLen >= 1 && \valid_read(oid + (0 .. oidLen - 1));
requires \forall integer k; 0 <= k < SNMP_AGENT_MAX_MIBS ==> context->mibTable[k] == \null || (\valid_read(context->mibTable[k]) && context->mibTable[k]->numObjects <= 0x3FFFFFFF && (context->mibTable[k]->numObjects > 0 ==> \valid_read(context->mibTable[k]->objects + (0 .. context->mibTable[k]->numObjects - 1))));
requires \separated(object, context, oid + (0 .. oidLen - 1));
terminates \true;
assigns *object;
ensures \result == NO_ERROR ==> \valid_read(*object);
exits \false;
@@ loop snmpFindMibObject 0
loop unroll 8;
loop invariant 0 <= i <= SNMP_AGENT_MAX_MIBS;
loop invariant found: res == 0 ==> \valid_read(objects + mid) && mid >= 0;
loop assigns i, objects, left, right, mid, n, res;
loop variant SNMP_AGENT_MAX_MIBS - i;
@@ loop snmpFindMibObject 1
loop unroll 4;
loop invariant 0 <= left <= right + 1 && right < context->mibTable[i]->numObjects && 0 <= mid;
loop invariant res == 0 ==> mid < context->mibTable[i]->numObjects;
loop assigns left, right, mid, n, res;
loop variant right - left + (res != 0 ? 1 : 0);
