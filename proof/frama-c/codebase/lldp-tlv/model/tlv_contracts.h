/* Generated from lldp_tlv.c: declaration contracts, after the types are complete. */
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_tlv.h"
/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   requires length>0 ==> \valid_read(value+(0..length-1)) && \initialized(value+(0..length-1));
   requires length>0 ==> \separated(lldpdu,value+(0..length-1));
   terminates \true;
   exits \false;
   assigns *lldpdu \from *lldpdu,value[0..length-1],type,index,length,replace,indirect:lldpdu,indirect:value;
   assigns \result \from indirect:lldpdu,indirect:*lldpdu,indirect:type,indirect:index,indirect:length,indirect:replace;
   ensures bounded: lldpdu->length <= sizeof(lldpdu->data);
   ensures unit_initialized: \initialized(&lldpdu->length) && \initialized(lldpdu->data+(0..lldpdu->length-1));
   ensures fits: \result==NO_ERROR ==> 2+length<=lldpdu->length;
   ensures unchanged: \result!=NO_ERROR ==> lldpdu->length==\old(lldpdu->length);
*/
error_t lldpSetTlv(LldpDataUnit *lldpdu, uint8_t type, uint_t index,
   const uint8_t *value, size_t length, bool_t replace);

/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   requires \valid(value) && \valid(length);
   requires \separated(lldpdu,value,length);
   terminates \true;
   exits \false;
   assigns lldpdu->pos, *length, \result \from *lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:type,indirect:index;
   assigns *value \from lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:type,indirect:index;
   ensures status: \result==NO_ERROR || \result==ERROR_NOT_FOUND;
   ensures found: \result==NO_ERROR ==> \initialized(value) && \initialized(length);
   ensures inside: \result==NO_ERROR ==>
      \exists integer o; 2<=o && o+*length<=lldpdu->length && *value==lldpdu->data+o;
*/
error_t lldpGetTlv(LldpDataUnit *lldpdu, uint8_t type, uint_t index,
   const uint8_t **value, size_t *length);

/*@
   requires \valid_read(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..0+lldpTlvReadCount(lldpdu->length,0)-1));
   requires \valid(&lldpdu->pos);
   requires \valid(tlv);
   requires \separated(lldpdu,tlv);
   terminates \true;
   exits \false;
   assigns tlv->pos \from indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1];
   assigns tlv->type,tlv->length \from lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1],indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1];
   assigns tlv->value \from lldpdu,indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1];
   assigns lldpdu->pos \from lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1],indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1];
   assigns \result \from indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->data[0..0+lldpTlvReadCount(lldpdu->length,0)-1];
   ensures \result==\old(lldpTlvStatus(lldpdu->data+0,lldpdu->length,0));
   ensures \initialized(&tlv->pos) && \initialized(&tlv->type) && \initialized(&tlv->length) && \initialized(&tlv->value);
   ensures tlv->pos==0;
   ensures \result!=NO_ERROR ==> lldpdu->pos==0 && tlv->type==0 && tlv->length==0 && tlv->value==\null;
   ensures \result==NO_ERROR ==> tlv->type==lldpTlvWireType{Pre}(lldpdu->data+0,0) && tlv->length==lldpTlvWireLength{Pre}(lldpdu->data+0,0);
   ensures \result==NO_ERROR ==> 1<=tlv->type<=127 && tlv->length<=511 && tlv->value==lldpdu->data+0+2 && lldpdu->pos==0+2+tlv->length && lldpdu->pos<=lldpdu->length;
   ensures \result==NO_ERROR ==> \valid_read(tlv->value+(0..tlv->length-1));
   ensures cursor_initialized: \initialized(&lldpdu->pos);
   ensures length_kept: lldpdu->length==\old(lldpdu->length) && \initialized(&lldpdu->length);
   ensures bytes_kept: \forall integer i; 0<=i<sizeof(lldpdu->data) ==>
      \initialized{Pre}(lldpdu->data+i) ==> \initialized(lldpdu->data+i);
*/
error_t lldpGetFirstTlv(LldpDataUnit *lldpdu, LldpTlv *tlv);

/*@
   requires \valid_read(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(&lldpdu->pos);
   requires \initialized(lldpdu->data+(lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1));
   requires lldpTlvStatus(lldpdu->data+0,lldpdu->length,lldpdu->pos)==NO_ERROR ==> \valid(&lldpdu->pos);
   requires \valid(tlv);
   requires \separated(lldpdu,tlv);
   terminates \true;
   exits \false;
   assigns tlv->pos \from lldpdu->pos,indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->pos,indirect:lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1];
   assigns tlv->type,tlv->length \from lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1],indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->pos,indirect:lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1];
   assigns tlv->value \from lldpdu,lldpdu->pos,indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->pos,indirect:lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1];
   assigns (&lldpdu->pos)[0..(lldpTlvStatus(lldpdu->data+0,lldpdu->length,lldpdu->pos)==NO_ERROR ? 0 : -1)] \from lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1],lldpdu->pos,indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->pos,indirect:lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1];
   assigns \result \from indirect:lldpdu,indirect:tlv,indirect:lldpdu->length,indirect:lldpdu->pos,indirect:lldpdu->data[lldpdu->pos..lldpdu->pos+lldpTlvReadCount(lldpdu->length,lldpdu->pos)-1];
   ensures \result==\old(lldpTlvStatus(lldpdu->data+0,lldpdu->length,lldpdu->pos));
   ensures \initialized(&tlv->pos) && \initialized(&tlv->type) && \initialized(&tlv->length) && \initialized(&tlv->value);
   ensures tlv->pos==\old(lldpdu->pos);
   ensures \result!=NO_ERROR ==> lldpdu->pos==\old(lldpdu->pos) && tlv->type==0 && tlv->length==0 && tlv->value==\null;
   ensures \result==NO_ERROR ==> tlv->type==lldpTlvWireType{Pre}(lldpdu->data+0,\old(lldpdu->pos)) && tlv->length==lldpTlvWireLength{Pre}(lldpdu->data+0,\old(lldpdu->pos));
   ensures \result==NO_ERROR ==> 1<=tlv->type<=127 && tlv->length<=511 && tlv->value==lldpdu->data+\old(lldpdu->pos)+2 && lldpdu->pos==\old(lldpdu->pos)+2+tlv->length && lldpdu->pos<=lldpdu->length;
   ensures \result==NO_ERROR ==> \valid_read(tlv->value+(0..tlv->length-1));
   ensures cursor_initialized: \initialized(&lldpdu->pos);
   ensures length_kept: lldpdu->length==\old(lldpdu->length) && \initialized(&lldpdu->length);
   ensures bytes_kept: \forall integer i; 0<=i<sizeof(lldpdu->data) ==>
      \initialized{Pre}(lldpdu->data+i) ==> \initialized(lldpdu->data+i);
*/
error_t lldpGetNextTlv(LldpDataUnit *lldpdu, LldpTlv *tlv);

/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   terminates \true;
   exits \false;
   assigns lldpdu->pos, lldpdu->length, lldpdu->data[0..\old(lldpdu->length)-1] \from *lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:type,indirect:index;
   assigns \result \from indirect:lldpdu,indirect:*lldpdu,indirect:type,indirect:index;
   ensures bounded: lldpdu->length <= sizeof(lldpdu->data);
   ensures unit_initialized: \initialized(&lldpdu->length) && \initialized(lldpdu->data+(0..lldpdu->length-1));
   ensures shorter: \result==NO_ERROR ==> lldpdu->length+2<=\old(lldpdu->length);
   ensures unchanged: \result!=NO_ERROR ==> lldpdu->length==\old(lldpdu->length);
*/
error_t lldpDeleteTlv(LldpDataUnit *lldpdu, uint8_t type, uint_t index);

/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   requires length>0 ==> \valid_read(value+(0..length-1)) && \initialized(value+(0..length-1));
   requires length>0 ==> \separated(lldpdu,value+(0..length-1));
   terminates \true;
   exits \false;
   assigns *lldpdu \from *lldpdu,value[0..length-1],oui,subtype,index,length,replace,indirect:lldpdu,indirect:value;
   assigns \result \from indirect:lldpdu,indirect:*lldpdu,indirect:oui,indirect:subtype,indirect:index,indirect:length,indirect:replace;
   ensures bounded: lldpdu->length <= sizeof(lldpdu->data);
   ensures unit_initialized: \initialized(&lldpdu->length) && \initialized(lldpdu->data+(0..lldpdu->length-1));
   ensures fits: \result==NO_ERROR ==> 6+length<=lldpdu->length;
   ensures unchanged: \result!=NO_ERROR ==> lldpdu->length==\old(lldpdu->length);
*/
error_t lldpSetOrgDefTlv(LldpDataUnit *lldpdu, uint32_t oui, uint8_t subtype,
   uint_t index, const uint8_t *value, size_t length, bool_t replace);

/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   requires \valid(value) && \valid(length);
   requires \separated(lldpdu,value,length);
   terminates \true;
   exits \false;
   assigns lldpdu->pos, *length, \result \from *lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:oui,indirect:subtype,indirect:index;
   assigns *value \from lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:oui,indirect:subtype,indirect:index;
   ensures status: \result==NO_ERROR || \result==ERROR_NOT_FOUND;
   ensures found: \result==NO_ERROR ==> \initialized(value) && \initialized(length);
   ensures inside: \result==NO_ERROR ==>
      \exists integer o; 2<=o && o+*length<=lldpdu->length && *value==lldpdu->data+o;
   ensures rank: \result==NO_ERROR ==> 6*index+6<=lldpdu->length;
   ensures length_kept: lldpdu->length==\old(lldpdu->length);
*/
error_t lldpGetOrgDefTlv(LldpDataUnit *lldpdu, uint32_t oui, uint8_t subtype,
   uint_t index, const uint8_t **value, size_t *length);

/*@
   requires \valid(lldpdu);
   requires \initialized(&lldpdu->length);
   requires lldpdu->length <= sizeof(lldpdu->data);
   requires \initialized(lldpdu->data+(0..lldpdu->length-1));
   terminates \true;
   exits \false;
   assigns lldpdu->pos, lldpdu->length, lldpdu->data[0..\old(lldpdu->length)-1] \from *lldpdu,indirect:lldpdu,indirect:*lldpdu,indirect:oui,indirect:subtype,indirect:index;
   assigns \result \from indirect:lldpdu,indirect:*lldpdu,indirect:oui,indirect:subtype,indirect:index;
   ensures bounded: lldpdu->length <= sizeof(lldpdu->data);
   ensures unit_initialized: \initialized(&lldpdu->length) && \initialized(lldpdu->data+(0..lldpdu->length-1));
   ensures shorter: \result==NO_ERROR ==> lldpdu->length+2<=\old(lldpdu->length);
   ensures unchanged: \result!=NO_ERROR ==> lldpdu->length==\old(lldpdu->length);
*/
error_t lldpDeleteOrgDefTlv(LldpDataUnit *lldpdu, uint32_t oui, uint8_t subtype,
   uint_t index);

