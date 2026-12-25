#include "ipv4/ipv4_multicast.c"
void proofNegativeCompareEntry(void) {
 Ipv4SrcAddrList a = {.numSources = 2, .sources = {1,1}};
 Ipv4SrcAddrList b = {.numSources = 2, .sources = {1,2}};
 bool_t result = ipv4CompareSrcAddrLists(&a, &b);
 /*@ assert true_control: result == TRUE; */
 /*@ assert false_set_equality: result == FALSE; */
}
