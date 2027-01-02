/* Contracts of the NetBIOS name helpers (netbios/nbns_common.c, not in this batch); proved on their real bodies in aux/nbns_names.c. */
#include "core/net.h"
#include "netbios/nbns_common.h"
#include <string.h>
/*@ requires length > 0 ==> \valid_read((uint8_t *)message+(0..length-1)) && \initialized((uint8_t *)message+(0..length-1)); requires dest == \null;
    terminates \true; exits \false; assigns \result \from indirect:((uint8_t *)message)[0..length-1], length, pos;
    ensures \result == 0 || (\result == pos + 34 && \result < length); */
size_t nbnsParseName(const NbnsHeader *message, size_t length, size_t pos, char_t *dest);
/*@ requires length > 0 ==> \valid_read((uint8_t *)message+(0..length-1)) && \initialized((uint8_t *)message+(0..length-1)); requires valid_read_string(name);
    terminates \true; exits \false; assigns \result \from indirect:((uint8_t *)message)[0..length-1], length, pos, indirect:name[0..]; */
bool_t nbnsCompareName(const NbnsHeader *message, size_t length, size_t pos, const char_t *name);
/*@ requires valid_read_string(src) && \valid(dest+(0..33)); terminates \true; exits \false; assigns dest[0..33] \from indirect:src[0..]; assigns \result \from \nothing;
    ensures \result == 34; ensures \initialized(dest+(0..33)); */
size_t nbnsEncodeName(const char_t *src, uint8_t *dest);
