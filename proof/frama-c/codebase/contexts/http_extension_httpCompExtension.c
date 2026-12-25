#include "http/http_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8 && CHAR_BIT==8,"Reviewed length truncation and octets");
void proofEvaGeneratedEntry(void) {
 char_t empty[4];empty[0]=0;
 char_t one[4];one[0]=(char_t)Frama_C_interval(1,255);one[1]=0;
 /*@ assert nonzero_extension: one[0]!=0; */
 bool_t result=httpCompExtension(empty,one);
 /*@ assert shorter_false: result==FALSE; */
 /*@ assert empty_suffix_unread: !\initialized(&empty[1]); */
 /*@ assert one_suffix_unread: !\initialized(&one[2]); */
 result=httpCompExtension(one,empty);
 /*@ assert empty_extension_domain: result==FALSE || result==TRUE; */
 char_t a=(char_t)Frama_C_interval(0,255),z=(char_t)Frama_C_interval(0,255);
 char_t pair[4];pair[0]=a;pair[1]=z;pair[2]=0;
 result=httpCompExtension(pair,one);
 /*@ assert pair_domain: result==FALSE || result==TRUE; */
 /*@ assert pair_short: a==0 ==> result==FALSE; */
 /*@ assert pair_preserved: pair[0]==a && pair[1]==z && pair[2]==0; */
 /*@ assert pair_suffix_unread: !\initialized(&pair[3]); */
 result=httpCompExtension(pair,pair);
 /*@ assert self_domain: result==FALSE || result==TRUE; */
 result=httpCompExtension(pair,pair+1);
 /*@ assert overlap_domain: result==FALSE || result==TRUE; */
 static const char_t readonlyName[]="index.HTML";
 static const char_t readonlyExt[]=".html";
 result=httpCompExtension(readonlyName,readonlyExt);
 /*@ assert readonly_domain: result==FALSE || result==TRUE; */
 /*@ assert readonly_preserved: readonlyName[6]=='H' && readonlyExt[1]=='h'; */
}
