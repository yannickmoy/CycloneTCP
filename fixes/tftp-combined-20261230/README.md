# Combined TFTP client repairs

Two changes are applied to `tftp/tftp_client.c`:

- [OpenFile](../tftp-open-file-send-error/README.md) propagates request-format
  `ERROR_INVALID_PARAMETER` and closes the rejected request. Other send errors
  retain the existing retransmission behavior.
- [ReadFile](../tftp-read-file-counter-alias/README.md) uses a local copy count so
  a destination/count alias cannot alter the remaining-capacity calculation.

[Source hashes](source-hashes.json) bind the original and applied source; the
[combined patch](implementation.patch) is the exact composition tested privately
and applied to main. Main C tokens match the approved upstream-plus-fixes
baseline. [Revalidation](revalidation.json) retains the nine affected queue
entries and their prior decisions; their general current-source proofs remain
open. Conservative whole-translation-unit invalidation includes the previously
reviewed BindToInterface entry.

## Native validation

The combined source passes 1,678 OpenFile checks, including all four
RRQ/WRQ × octet/netascii permanent-request rejection cases. The original source
fails the repaired rejection oracle.

Transient-allocation tests execute the actual socket-send, UDP, buffer
allocation, request-formatting, event and retransmission bodies. Each source
view passes 92 checks across four request/mode cases, including 16 injected
allocation failures and four real allocations. Allocation pressure retains the
request for retry; recovery reaches the real invalid-destination outcome; retry
exhaustion returns timeout. The original all-send-error cleanup proposal is
retained separately and is not the applied implementation.

ReadFile passes 36 alias/capacity cases and 1,050,917 existing matrix checks.
Its original alias witness triggers ASan on the byte immediately beyond an
eight-byte count object. The combined repaired witness returns success, count
eight and position eight. These are finite native checks, not a general
protocol, callback-effect or arbitrary-alias theorem.

## Formal evidence and replay

Fresh imports bind the combined original body and existing contracts. Bounded
independent and Eva→WP checks are complete as attempts: 14 Eva contexts,
10 complete WP exports and eight timeouts. Both independent targets timed out;
partial caller exports remain open. A complete export is not a complete proof. The old Read alias caller expects position four; the changed
behavior is position two. Its stale assertion and a separate corrected caller
revision are retained explicitly. The corrected assertion is Valid in Eva; combined WP remains 111/134
(target111/132, caller0/2). Target/helper contracts are unchanged.

The [validation record](validation.json) binds the sealed [full handoff](HANDOFF.md),
external result/manifest and coordinator checks. The coordinator rehashed all
3,867 manifest files, checked 208 existing source dependencies and 24 selected
source comparisons, and published 53 reusable files (374,649 bytes). Python syntax
and three relocated CLI startup checks pass; this is source publication, not
an additional proof replay. See the [current runner entry points](../../proof/frama-c/specs/runners/packages/tftp-client-combined-repairs/README-current.md).

The final private runs retain the frozen runtime-v4 capture scope: Python
stdlib caches are included, but package/input-root `__pycache__` directories
are excluded. Why3 configurations are explicitly supplied. The newer main
runtime census does not expand these captures retroactively; no missing-cache
mutation or effect has been established.

External evidence:
`/home/moy/framac-proof-evidence/worker-dhcp/tftp-client-combined-integration-20261230/`.
Coordinator application/check receipts:
`/home/moy/framac-proof-evidence/integration-pending-20261230/`.
No raw solver state, logs or native binaries are stored in this source directory.
