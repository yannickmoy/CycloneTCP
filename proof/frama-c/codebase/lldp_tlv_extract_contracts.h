#ifndef PROOF_LLDP_TLV_EXTRACT_CONTRACTS_H
#define PROOF_LLDP_TLV_EXTRACT_CONTRACTS_H
#include "lldp/lldp.h"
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
*/
error_t lldpGetNextTlv(LldpDataUnit *lldpdu, LldpTlv *tlv);
#endif
