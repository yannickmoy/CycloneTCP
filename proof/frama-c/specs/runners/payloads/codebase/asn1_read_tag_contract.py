"""Modular asn1ReadTag proof contract and annotation-only loop hints.

The returned payload is a view into the input, not a byte copy.
The contract allows partial descriptor writes on errors. See ASN1_READ_TAG_MODULAR.md.
"""
from pathlib import Path
CONTRACT = Path(__file__).with_name('asn1-read-tag.acsl').read_text()

def annotate(body):
    high = '      for(i = 1; ; i++)'
    long = '      for(tag->length = 0; n > 0; n--)'
    payload = '\n   //Point to the contents octets\n   tag->value = data + i;'
    for mark in (high, long, payload):
        assert body.count(mark) == 1, mark
    body = body.replace(high, r'''      /*@ loop invariant 1 <= i <= length;
          loop invariant \initialized(&tag->objType);
          loop invariant \initialized(data+(0 .. length-1));
          loop assigns i,tag->objType;
          loop variant length-i;
      */
''' + high)
    body = body.replace(long, r'''      /*@ loop invariant 0 <= n <= sizeof(size_t);
          loop invariant 2 <= i <= length;
          loop invariant n <= length-i;
          loop invariant \initialized(&tag->length);
          loop invariant \initialized(data+(0 .. length-1));
          loop assigns n,i,tag->length;
          loop variant n;
      */
''' + long)
    body = body.replace(payload, '\n' + r'   /*@ assert payload_initialized: \initialized(data+(i .. i+tag->length-1)); */' + payload)
    return CONTRACT + body

def write_header(source, destination):
    text = source.read_text()
    mark = 'error_t asn1ReadTag('
    assert text.count(mark) == 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text.replace(mark, CONTRACT + mark))
