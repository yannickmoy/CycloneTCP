# Ethernet CRC verification guards

`ethCheckCrc` remains **unreviewed for software verification**. The modular candidate passes30/32 independent goals; with the actual bitwise CRC helper inlined it passes60/63, including18/21runtime checks. The remaining obligations concern byte-pointer validity and initialization. Production code and models are unchanged.

The **short-frame/hardware scope** passes26/26 independent goals, including all five direct runtime checks. Frames shorter than18bytes return `ERROR_INVALID_LENGTH` without reading either pointer. Hardware verification reads only the stored NIC-driver pointer and its `autoCrcVerif` field, then returns `NO_ERROR`; NULL frame pointers and SIZE_MAX lengths remain allowed. A checked assertion proves the software call unreachable. The full caller passes6/6, with63Valid,3Dead and one deliberate false property; all30call preconditions and both dependency clauses validate.

The general candidate preserves the full size_t domain with conditional termination: short frame, hardware verification, or software length at most UINT_MAX. Larger software lengths inherit the32-bit CRC loop-counter wrap. A matched variant control passes4/4 under the genuine condition and fails the outer decrease when changed to unconditional termination. No oversized software request is run natively.

Final general callers pass9/9 modular and13/13 with the actual helper inlined, with90/113Valid properties respectively and one deliberate false assertion each. All49call preconditions, ten genuine caller assertions and three target dependency clauses validate. These concrete18-byte CRC examples do not close the independent helper proof. Nonzero hardware flags are partitioned into positive and negative ranges, and Eva slevel400 avoids observed bit-loop merging. Earlier imprecise contexts are retained.

**458,754 actual handler calls** pass ASan/UBSan, including196609executions of the original CRC helper. An independent arithmetic oracle covers valid frames, single-bit corruption, all16-bit prefix patterns, read-only and partial objects, frame/interface byte aliases and complete initialized-object frames. Seven strict callers, three rejected false postconditions, matched termination controls and31policy/15feature tests pass.

[Evidence](ethernet-check-crc-results.json); candidates: [hardware scope](ethernet-check-crc-hardware-modular-proof.patch), [general modular](ethernet-check-crc-general-modular-proof.patch), [actual-helper view](ethernet-check-crc-general-inlined-proof.patch).

Replay from CycloneTCP using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_check_crc.py --run proof/frama-c/codebase/out-ethernet-check-crc-baseline --mode hardware --implementation modular --out FRESH_HARDWARE
python3 proof/frama-c/codebase/verify_ethernet_check_crc.py --run proof/frama-c/codebase/out-ethernet-check-crc-baseline --mode general --implementation inlined --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ethernet_check_crc_native.py --run proof/frama-c/codebase/out-ethernet-check-crc-baseline --out FRESH_NATIVE
~~~
