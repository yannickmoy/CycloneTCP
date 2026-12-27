# TFTP server connection lookup

The general lookup remains **unreviewed at110/116 independent goals**. All46direct runtime checks pass, but four IPv6 `memcmp` preconditions, prefix-invariant preservation and a checked match assertion remain open. Later postconditions can depend on that assertion; they are not a completed general first-match proof.

An explicit **no eligible IPv6 pair** scope passes116/116, including46runtime checks. It excludes only comparisons where both address lengths are16. IPv4, unspecified, invalid and mismatched-length addresses remain available, including a single IPv6-length argument. Both protocol features and the original comparator remain enabled. The proof establishes the first matching connection, NULL exactly when no match exists, no writes and termination.

The **closed/interface-mismatch scope** passes91/91. It permits aNULL query and uninitialized address/port fields. Only nonclosed entries need initialized interface pointers, which must be valid-or-NULL; their pointees are not read. A checked assertion excludes the original comparison branch. No separation requirement is added. Contracts require a readable connection array; on searched entries they initialize ports conservatively before address comparison.

Full combined replays pass31/31 for the non-IPv6-pair scope and20/20 for the guarded scope. The general replay remains29/30 with its prefix invariant unknown. All63/70/10respective caller preconditions and2/2/1dependency clauses validate. General and scoped search callers exercise IPv4, zero/invalid lengths and first-match behavior, not IPv6 equality. Typed union and excluded-cast warnings remain archived.

**1,048,579 actual lookup calls** and **131,072 standalone comparator calls** pass ASan/UBSan with both original source files and host `memcmp`. An independent oracle covers IPv4/IPv6, duplicate matches, state/interface/port filters, query/table aliasing, read-only and partial objects, and complete initialized-object frames. Seven strict callers, three rejected false posts, an incorrect-variant control and31policy/15feature tests pass.

The final proof adds an explicit stored-pointer requirement and checked local assertions, and splits an equivalent postcondition. It does not increase timeouts or change production C, annotations or installed models.

[Evidence](tftp-connection-lookup-results.json); candidates: [general](tftp-connection-lookup-general-proof.patch), [no IPv6 pair](tftp-connection-lookup-non-ipv6-pair-proof.patch), [guarded](tftp-connection-lookup-guarded-proof.patch). Use the generated profile and helper/header views through the replay driver.

~~~sh
python3 proof/frama-c/codebase/verify_tftp_connection_lookup.py --run proof/frama-c/codebase/out-tftp-connection-lookup-baseline --mode general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tftp_connection_lookup.py --run proof/frama-c/codebase/out-tftp-connection-lookup-baseline --mode non-ipv6-pair --out FRESH_SCOPED
python3 proof/frama-c/codebase/verify_tftp_connection_lookup_native.py --run proof/frama-c/codebase/out-tftp-connection-lookup-baseline --out FRESH_NATIVE
~~~
