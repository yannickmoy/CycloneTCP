# LLDP: element length check and 802.3 power extension bits

Two independent defects, found while proving the reserved LLDP files. The patch
applies to the private copy `claude/CycloneTCP`. It is not reviewed or accepted.

## 1. `lldpSetTlv`, `lldpSetOrgDefTlv` (`lldp/lldp_tlv.c`): unchecked length

`length` is a `size_t` that is added to the header size before any check.

* A length close to `SIZE_MAX` wraps the sum, passes the size test and reaches
  `osMemcpy` with the huge length (ASan: `negative-size-param`).
* When `LLDP_MAX_LLDPDU_SIZE` is above 513 (the default is 500, the maximum 1500),
  a length above 511 is accepted although the header has 9 bits for it. A
  600-byte string is stored and read back as 88 bytes, so the rest of the unit is
  misread.

Repair: refuse lengths above `LLDP_MAX_TLV_INFO_LEN` (511) or
`LLDP_MAX_ORG_SPECIFIC_INFO_LEN` (507) with `ERROR_INVALID_LENGTH`, before any
change to the unit.
Lengths that fit the field behave as before.

## 2. `lldpDot3SetLocalPowerViaMdi` (`lldp/lldp_ext_dot3.c`): two fields never written

The data link layer extension is built in the agent's shared buffer, but `pd4pid`
and `reserved` are not assigned. The caller's `pd4pid` value is ignored and old
buffer bits are transmitted in its place.

Repair: copy `pd4pid`, set `reserved` to zero.

## Replay

```sh
sh fixes/lldp-tlv-and-power-extension/run_regression.sh . /tmp/lldp-regression
```

Exit 0 on the repaired source; every test fails on the original. Proof results are
in `proof/frama-c/codebase/lldp-tlv/`.
