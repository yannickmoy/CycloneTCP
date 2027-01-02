/* Weaker forms of the contracts proved on lldp/lldp_tlv.c in the previous batch: only what the MIB loops need. */
/*@ predicate lldpUnitOk(LldpDataUnit *u) = \valid(u) && \initialized(&u->length) && u->length<=sizeof(u->data) && \initialized(&u->data[0..u->length-1]); */
/*@ requires lldpUnitOk(lldpdu) && \valid(tlv) && \separated(lldpdu,tlv); terminates \true; exits \false;
    assigns *tlv \from indirect:lldpdu, *lldpdu; assigns lldpdu->pos \from *lldpdu; assigns \result \from indirect:*lldpdu;
    ensures \initialized(&tlv->type) && \initialized(&tlv->length) && \initialized(&tlv->value) && \initialized(&lldpdu->pos);
    ensures \result==NO_ERROR ==> lldpdu->pos<=lldpdu->length && \valid_read(tlv->value+(0..tlv->length-1)) && \initialized(tlv->value+(0..tlv->length-1)); */
error_t lldpGetFirstTlv(LldpDataUnit *lldpdu, LldpTlv *tlv);
/*@ requires lldpUnitOk(lldpdu) && \initialized(&lldpdu->pos) && lldpdu->pos<=lldpdu->length && \valid(tlv) && \separated(lldpdu,tlv); terminates \true; exits \false;
    assigns *tlv \from indirect:lldpdu, *lldpdu; assigns lldpdu->pos \from *lldpdu; assigns \result \from indirect:*lldpdu;
    ensures \initialized(&tlv->type) && \initialized(&tlv->length) && \initialized(&tlv->value) && \initialized(&lldpdu->pos);
    ensures \result==NO_ERROR ==> \old(lldpdu->pos)+2<=lldpdu->pos<=lldpdu->length && \valid_read(tlv->value+(0..tlv->length-1)) && \initialized(tlv->value+(0..tlv->length-1));
    ensures \result!=NO_ERROR ==> lldpdu->pos==\old(lldpdu->pos); */
error_t lldpGetNextTlv(LldpDataUnit *lldpdu, LldpTlv *tlv);
