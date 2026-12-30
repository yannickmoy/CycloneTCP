# Modbus client cleanup under an assumed zeroizer contract

This supplements the [original implementation-level investigation](MODBUS_CLIENT_DEINIT.md).
The saved modular experiment discharges the existing resource-free function
contract with independent WP using Bytes, conditional on the explicit
`cryptoZeroizeMem` contract. The recorded caller closes with Eva+WP using Typed.
These are separate results, not a union of obligations from different models.

| Saved analysis | Valid / generated goals |
| --- | ---: |
| Independent WP, Bytes | 107/107 |
| Independent WP, Typed | 100/107 |
| Eva+WP recorded caller, Typed | 12/12 |
| Eva+WP recorded caller, Bytes, 3 seconds | 11/12 |
| Eva+WP recorded caller, Bytes, 10 seconds | 11/12 |
| Deliberately false postcondition, Bytes | 0/1 |

The remaining Bytes caller goal is `proofEvaGeneratedEntry_assert_embedded_0`,
preserving the fields surrounding an embedded client object. Typed proves it
with Qed. A further Bytes experiment is not needed to report the existing Typed
caller result.

The input is NULL or a writable client object whose socket, TLS context, ticket,
ticket ALPN and server-name pointers are initialized and NULL. Other bytes may
be uninitialized. The target's declaration and definition retain the existing
resource-free contract. This is not a proof of cleanup with live resources.

The [assumed zeroizer specification](modbus-client-deinit-zeroize-contract/evidence/crypto-zeroize-contract.h)
requires a writable byte range, limits writes to that range, specifies initialized
zero bytes, and promises termination without abnormal exit. The original
volatile-dispatch implementation is not proved against that contract. The other
two cleanup helpers remain inlined; Eva uses the zeroizer specification explicitly.
Existing libc assumptions, generated safe clauses, feature configuration and
memory-model hypotheses remain applicable. Unsupported alignment/function-pointer
checks remain documented in the logs and are not covered by generated-goal totals.
The terminal caller false assertion is reported as `Invalid or unreachable`;
neither this nor the unproved false postcondition is a consistency certificate.

The import validates six complete saved WP schedules, unique goal/behavior
identities, verdict/boolean agreement, eight generated-input hashes for each
successful replay, matching target C/H contracts, and executable target tokens
against current source. It preserves all 102 original files, including the first
failed preparation and the longer Bytes timeout. No new proof or native run was
performed for this import.

The original experiment recorded only its generated inputs and an unchanged
completion flag. It did not save a complete contemporaneous external
source/header/tool/model capture or separate phase-exit receipts. A current
snapshot does not recreate that provenance. This supplement remains
`reviewed=false`, `accepted=false`, and `certified=false`; it does not promote the
general API or close the original implementation-level investigation.

[Machine-readable results](modbus-client-deinit-zeroize-contract-results.json)
retain the open goals, selected raw property rows, assumptions and validation
qualifications. The [import manifest](modbus-client-deinit-zeroize-contract/integration-manifest.json)
hashes the copied evidence and new recording tools.

Read-only validation from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/modbus-client-deinit-zeroize-contract/verify_saved_results.py
```

The [original README](modbus-client-deinit-zeroize-contract/evidence/README.md)
contains the replay and GUI commands. Original absolute paths and external
baseline dependencies are deliberately retained in copied commands; this is a
historical evidence snapshot, not a relocated analysis rerun.

The active coordinator owns the central queue. It should attach this supplement
to the existing `investigated_modbus_client_deinit` record, preserve the original
results, and retain the conditional qualification and review status.
