#include "lldp/lldp_tlv.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stddef.h>
_Static_assert(sizeof(LldpMgmtAddrTlv1)==2 && sizeof(LldpMgmtAddrTlv2)==6 && offsetof(LldpMgmtAddrTlv2,oidLen)==5,"Reviewed layout");
void proofEvaGeneratedEntry(void){
 uint8_t b=(uint8_t)Frama_C_interval(0,255);
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=0;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=1;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=2;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=3;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=4;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=5;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=6;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=7;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=8;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=9;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=10;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=11;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=12;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=13;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=14;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=15;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=16;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=17;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=18;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=19;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=20;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=21;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=22;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=23;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=24;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=25;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=26;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=27;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=28;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=29;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=30;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=31;value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=0;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=1;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=2;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=7;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=8;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=9;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=38;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=166;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 { uint8_t value[166];
 const uint8_t a=(uint8_t)Frama_C_interval(32,255);value[0]=a;if(a>=1 && a<=31)value[a+6]=b;
 const LldpMgmtAddrTlv1 *one=NULL;const LldpMgmtAddrTlv2 *two=NULL;
 const size_t length=SIZE_MAX;error_t expected=(length<2 || a<1 || a>31 || length<a+7U || b>128 || length<a+7U+b)?ERROR_INVALID_SYNTAX:NO_ERROR;
 error_t e=lldpDecodeMgmtAddrTlv(value,length,&one,&two);
 /*@ assert status: e==expected; */
 /*@ assert success: e==NO_ERROR ==> one==(LldpMgmtAddrTlv1 *)value && two==(LldpMgmtAddrTlv2 *)(value+a+1); */
 /*@ assert error: e!=NO_ERROR ==> one==\null && two==\null; */
 }
 error_t e=lldpDecodeMgmtAddrTlv(NULL,1,NULL,NULL);
 /*@ assert null_short: e==ERROR_INVALID_SYNTAX; */
 {
 uint8_t fresh[8];fresh[0]=1;fresh[7]=0;const LldpMgmtAddrTlv1 *one;const LldpMgmtAddrTlv2 *two;
 e=lldpDecodeMgmtAddrTlv(fresh,8,&one,&two);
 /*@ assert minimal_reads: e==NO_ERROR && one==(LldpMgmtAddrTlv1 *)fresh && two==(LldpMgmtAddrTlv2 *)(fresh+2); */
 e=lldpDecodeMgmtAddrTlv(fresh,SIZE_MAX,NULL,NULL);
 /*@ assert optional_outputs: e==NO_ERROR; */
 const LldpMgmtAddrTlv1 * const readonly_one=NULL;const LldpMgmtAddrTlv2 * const readonly_two=NULL;
 e=lldpDecodeMgmtAddrTlv(NULL,1,(const LldpMgmtAddrTlv1 **)&readonly_one,(const LldpMgmtAddrTlv2 **)&readonly_two);
 /*@ assert readonly_short: e==ERROR_INVALID_SYNTAX && readonly_one==\null && readonly_two==\null; */
 }
}

