#include "http/http_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(CHAR_MIN==-128 && CHAR_MAX==127 && sizeof(uint_t)==4,"Reviewed char and mask widths");
void proofEvaGeneratedEntry(void) {
 char bytes[4];
 char b0=Frama_C_interval(-128,127),b1=Frama_C_interval(-128,127),b2=Frama_C_interval(-128,127),b3=Frama_C_interval(-128,127);
 bytes[0]=b0;bytes[1]=b1;bytes[2]=b2;bytes[3]=b3;
 uint_t mask=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t e;
 e=httpCheckCharset(bytes,0,mask);
 /*@ assert status_0: e==NO_ERROR || e==ERROR_INVALID_SYNTAX; */
 /*@ assert octet_0: (mask & HTTP_CHARSET_OCTET)!=0 ==> e==NO_ERROR; */
 e=httpCheckCharset(bytes,1,mask);
 /*@ assert status_1: e==NO_ERROR || e==ERROR_INVALID_SYNTAX; */
 /*@ assert octet_1: (mask & HTTP_CHARSET_OCTET)!=0 ==> e==NO_ERROR; */
 e=httpCheckCharset(bytes,2,mask);
 /*@ assert status_2: e==NO_ERROR || e==ERROR_INVALID_SYNTAX; */
 /*@ assert octet_2: (mask & HTTP_CHARSET_OCTET)!=0 ==> e==NO_ERROR; */
 e=httpCheckCharset(bytes,3,mask);
 /*@ assert status_3: e==NO_ERROR || e==ERROR_INVALID_SYNTAX; */
 /*@ assert octet_3: (mask & HTTP_CHARSET_OCTET)!=0 ==> e==NO_ERROR; */
 e=httpCheckCharset(bytes,4,mask);
 /*@ assert status_4: e==NO_ERROR || e==ERROR_INVALID_SYNTAX; */
 /*@ assert octet_4: (mask & HTTP_CHARSET_OCTET)!=0 ==> e==NO_ERROR; */
 e=httpCheckCharset(bytes,4,0);
 /*@ assert zero_mask: e==ERROR_INVALID_SYNTAX; */
 e=httpCheckCharset(bytes,4,HTTP_CHARSET_OCTET);
 /*@ assert octet_all_bytes: e==NO_ERROR; */
 /*@ assert source_preserved: bytes[0]==b0 && bytes[1]==b1 && bytes[2]==b2 && bytes[3]==b3; */
 e=httpCheckCharset(NULL,0,mask);
 /*@ assert empty_null: e==NO_ERROR; */
 e=httpCheckCharset(bytes+4,0,mask);
 /*@ assert empty_one_past: e==NO_ERROR; */
 char unwritten;
 e=httpCheckCharset(&unwritten,0,0);
 /*@ assert empty_unwritten: e==NO_ERROR && !\initialized(&unwritten); */
 char nul=0,space=32;
 e=httpCheckCharset(&nul,1,HTTP_CHARSET_TCHAR);
 /*@ assert observed_nul_token: e==NO_ERROR; */
 e=httpCheckCharset(&space,1,HTTP_CHARSET_VCHAR);
 /*@ assert observed_space_visible: e==NO_ERROR; */
}
