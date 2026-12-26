#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer profile");
void proofEvaGeneratedEntry(void) {
 uint8_t x=(uint8_t)Frama_C_interval(1,127),y=(uint8_t)Frama_C_interval(128,255);
 { char_t data[]={0,77,88};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,0,&pos,(const char_t *)data,1);
 /*@ assert status_0: e==NO_ERROR; */
 /*@ assert cursor_0: pos<=0; */
 /*@ assert tail_0: out[5]==96; */
 }
 { char_t data[]={0,77,88};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,0,&pos,(const char_t *)data,0);
 /*@ assert status_1: e==ERROR_BUFFER_OVERFLOW; */
 /*@ assert cursor_1: pos<=0; */
 /*@ assert tail_1: out[5]==96; */
 }
 { char_t data[]={0,77,88};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,1,&pos,(const char_t *)data,0);
 /*@ assert status_2: e==NO_ERROR; */
 /*@ assert cursor_2: pos<=1; */
 /*@ assert tail_2: out[5]==96; */
 }
 { char_t data[]={x,0,88};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,0,&pos,(const char_t *)data,1);
 /*@ assert status_3: e==ERROR_BUFFER_OVERFLOW; */
 /*@ assert cursor_3: pos<=0; */
 /*@ assert tail_3: out[5]==96; */
 }
 { char_t data[]={x,0,88};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,1,&pos,(const char_t *)data,1);
 /*@ assert status_4: e==NO_ERROR; */
 /*@ assert cursor_4: pos<=1; */
 /*@ assert tail_4: out[5]==96; */
 }
 { char_t data[]={x,y,0};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,2,&pos,(const char_t *)data,1);
 /*@ assert status_5: e==ERROR_BUFFER_OVERFLOW; */
 /*@ assert cursor_5: pos<=2; */
 /*@ assert tail_5: out[5]==96; */
 }
 { char_t data[]={x,y,0};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,3,&pos,(const char_t *)data,1);
 /*@ assert status_6: e==NO_ERROR; */
 /*@ assert cursor_6: pos<=3; */
 /*@ assert tail_6: out[5]==96; */
 }
 { char_t data[]={x,y,0};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,3,&pos,(const char_t *)data,0);
 /*@ assert status_7: e==ERROR_BUFFER_OVERFLOW; */
 /*@ assert cursor_7: pos<=3; */
 /*@ assert tail_7: out[5]==96; */
 }
 { char_t data[]={x,y,0};uint8_t out[6]={91,92,93,94,95,96};size_t pos=0;error_t e=mibEncodeString(out,4,&pos,(const char_t *)data,0);
 /*@ assert status_8: e==NO_ERROR; */
 /*@ assert cursor_8: pos<=4; */
 /*@ assert tail_8: out[5]==96; */
 }
 { char_t empty[]={0};error_t e=mibEncodeString(NULL,SIZE_MAX,NULL,empty,-1); /*@ assert empty: e==NO_ERROR; */ }
 { static const char_t data[]={65,0};static const size_t pos=0;error_t e=mibEncodeString(NULL,0,(size_t *)&pos,data,0); /*@ assert readonly_error: e==ERROR_BUFFER_OVERFLOW && pos==0; */ }
 { uint8_t out[5];size_t pos=1;static const char_t data[]={65,0};error_t e=mibEncodeString(out,4,&pos,data,0); /*@ assert fresh_success: e==NO_ERROR && pos==3 && out[1]==1 && out[2]==65; */ /*@ assert unused_prefix: !\initialized(out+0); */ /*@ assert unused_suffix: !\initialized(out+4); */ }
}
