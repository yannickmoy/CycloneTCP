# Ethernet frame padding

`ethPadFrame` is reviewed at **78/78 independent goals, including34runtime checks**, both with the actual append body in a custom view and through a fresh main-verifier run. The adopted patch changes annotations only. Its canonical caller validates49target properties and70call preconditions.

The contract covers the full size_t length domain. Lengths at least60 leave the buffer unused and permit a read-only length. Smaller lengths read only the descriptor count and capacity; full or inverted capacity returns `ERROR_FAILURE` without writes. Success requires writable length/count/new descriptor and separation of the length from the fields written during append. It guarantees length60, one appended descriptor with the exact padding length and size0, initialized outputs and bounded writes. Existing payload and unused descriptor contents need not be initialized.

A no-write scope passes61/61. Both target-only caller replays pass2/2; all eight general dependency clauses and both guarded dependency clauses validate. Full concrete caller WP aborts on the flexible descriptor array. This limitation is retained separately from the independent proof.

Exact zero-byte postconditions are **not adopted**: that candidate passes78/81, including when constant initialization is enabled. Validity, initialization and zero contents through the stored void pointer remain open in WP. Concrete Eva callers and native tests observe the correct zeros but do not close these universal postconditions.

**1,376,259 actual calls pass ASan/UBSan** with independent descriptor and zero-byte checks. Coverage includes all short lengths, size_t endpoints, multiple descriptor positions, full/inverted capacities, repeated no-padding calls, read-only guards, partially initialized objects and overlap with a previous descriptor. The overlap fixtures use the configured GCC union layout, not a portable alias claim.

Seven strict callers, five rejected false postconditions, a rejected removed-guard assertion, unchanged executable-token/preprocessor checks,31policy tests and15feature tests complete the controls. Both original executable bodies are retained. The baseline timed out; generic skipped alignment notices remain in the logs.

[Evidence](ethernet-padding-results.json), [adopted annotations](ethernet-padding-proof.patch), [guarded candidate](ethernet-padding-guarded-proof.patch), [zero-value candidate](ethernet-padding-values-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_padding.py --run proof/frama-c/codebase/out-ethernet-padding-baseline --mode general --context target --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ethernet_padding.py --run proof/frama-c/codebase/out-ethernet-padding-baseline --mode guarded --context target --out FRESH_GUARDED
python3 proof/frama-c/codebase/verify_ethernet_padding_native.py --run proof/frama-c/codebase/out-ethernet-padding-baseline --out FRESH_NATIVE
~~~
