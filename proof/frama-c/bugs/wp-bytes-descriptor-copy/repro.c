/* SPDX-License-Identifier: Apache-2.0 */
#include <stddef.h>
#include <stdint.h>
#include <string.h>
#ifdef NO_POINTER_DEPENDENCY
#define POINTER_DEPENDENCY
#else
#define POINTER_DEPENDENCY , indirect:tag
#endif
typedef struct { int constructed; unsigned objClass, objType; size_t length; const uint8_t *value; size_t totalLength; } Tag;
typedef struct { char role[33]; } Connection;
/*@ requires length>0 ==> \valid_read(data+(0 .. length-1));
    requires length>0 ==> \initialized(data+(0 .. length-1));
    requires \valid(tag);
    requires length>0 ==> \separated(tag,data+(0 .. length-1));
    assigns *tag \from *tag,data,data[0 .. length-1],length POINTER_DEPENDENCY;
    ensures \result==0 ==> tag->constructed==((data[0]&32)!=0) && tag->objClass==(data[0]&192) && tag->objType==(data[0]&31);
    ensures \result==0 ==> \initialized(&tag->constructed) && \initialized(&tag->objClass) && \initialized(&tag->objType);
    ensures \result==0 ==> length>=2 && tag->value==data+2 && tag->length==data[1] && tag->length<=length-2;
    ensures \result==0 ==> \initialized(&tag->length) && \initialized(&tag->value);
*/
int parse(Tag *tag,const uint8_t *data,size_t length)
{
 if(length<2) return 239;
 if(data[1]>length-2) return 239;
 tag->constructed=((data[0]&32)!=0); tag->objClass=data[0]&192; tag->objType=data[0]&31;
 tag->length=data[1]; tag->value=data+2;
 return 0;
}
/*@ requires data==\null || \object_pointer(data);
    requires length>0 ==> \valid_read(data+(0 .. length-1)) && \initialized(data+(0 .. length-1));
    requires length>=2 ==> (data[0]&31)<31 && (data[1]&128)==0;
    requires length>=2 && data[0]==12 && data[1]<=length-2 && data[1]<=32 ==>
      \valid(c->role+(0 .. data[1])) && \separated(c->role+(0 .. data[1]),data+(0 .. length-1));
    assigns c->role[0 .. 32];
*/
int reproduce(Connection *c,const uint8_t *data,size_t length)
{
 Tag tag;
 int error=parse(&tag,data,length);
 if(error) return error;
 if(tag.constructed) return 247;
 if(tag.objClass) return 242;
 if(tag.objType!=12) return 240;
 if(tag.length<=32) {
  /*@ assert pointer: tag.value==data+2; */
  /*@ assert count: tag.length==data[1]; */
BeforeCopy:
  memcpy(c->role,tag.value,tag.length);
#if defined(EXACT_POST)
  /*@ assert copied: memcmp{Here,BeforeCopy}((char*)c->role,(char*)\at(tag.value,BeforeCopy),\at(tag.length,BeforeCopy))==0; */
#elif defined(SOURCE_FRAME)
  /*@ assert copied: memcmp{Here,BeforeCopy}((char*)\at(tag.value,BeforeCopy),(char*)\at(tag.value,BeforeCopy),\at(tag.length,BeforeCopy))==0; */
#elif defined(NEGATIVE_CONTROL)
  /*@ assert copied: memcmp{Here,Here}((char*)c->role,(char*)tag.value,tag.length)!=0; */
#else
  /*@ assert copied: memcmp{Here,Here}((char*)c->role,(char*)tag.value,tag.length)==0; */
#endif
  c->role[tag.length]=0;
 }
 return 0;
}
