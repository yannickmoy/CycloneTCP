# Repaired dhcpAddOption investigation

Self-reviewed local submission; reviewed/accepted/certified remain false. No production executable change was made in this work unit. The function remains unaccepted.

The full candidate retains NULL/short-count/null-payload/oversized/capacity error precedence, readonly count on error paths, and arbitrary unread packet/payload storage. Append requirements cover only reached count/tail/source storage, memcpy separation and a real packet-base object. Header-source aliases and count/output overlap are retained. The final candidate allows indeterminate source bytes; copied-value postconditions apply only to entry-initialized bytes or source bytes written as the new header before copying. There is no whole-packet initialization or blanket count/tail separation requirement.

The separate error-only candidate specifies all actual early returns, including SIZE_MAX capacity rejection, and no memory writes. It excludes successful appends expressly; the broad candidate and all open append obligations remain available separately. It must not be installed as a replacement public contract.

## Exact exported schedules

Counts below are successful nonempty exported obligations only. Incomplete attempts remain diagnostics. Per-function counts, exact four-field identities, unproved rows, complete literal seven-column CSVs, warnings and actual argv are in the recorded validation output.

| Phase / selection | Valid / exported |
| --- | --- |
| proof-01/independent | incomplete; exit -9, timeout=True |
| proof-01/modular-callers | 75/104 |
| proof-01/proofErrors-combined | 332/344 |
| proof-01/proofAppend-combined | 347/359 |
| proof-01/proofHeaderAlias-combined | 347/360 |
| proof-01/proofCountAlias-combined | 333/344 |
| proof-01/ordinary-client | 52/172 |
| proof-01/ordinary-server | incomplete; exit -9, timeout=True |
| proof-01/false-post | 4/16 |
| proof-01/missing-requirements | 44/67 |
| broad-final-proof-01/independent | incomplete; exit -9, timeout=True |
| broad-final-proof-01/modular-callers | 82/121 |
| broad-final-proof-01/combined | 288/288 |
| broad-final-proof-01/ordinary-client | 51/172 |
| broad-final-proof-01/false-post | 4/16 |
| broad-final-proof-01/missing-requirements | 47/77 |
| errors-proof-01/independent | 151/151 |
| errors-proof-01/modular-callers | 29/32 |
| errors-proof-01/combined | 5/6 |
| errors-proof-01/false-post | 6/16 |
| errors-proof-01/missing-requirements | 9/16 |
| broad-inventory-01/qed-inventory | 518/609 |

## Native observations

- native-01/original: PASS actual_calls=423402 matrix=423279 readonly_error=1 header_alias=1 count_alias=1
- native-01/view: PASS actual_calls=423402 matrix=423279 readonly_error=1 header_alias=1 count_alias=1
- broad-final-native-01/original: build exit 1
- broad-final-native-01/view: build exit 1
- errors-native-01/original: PASS error_calls=31 readonly=1 outside_subtheorem_append=1
- errors-native-01/view: PASS error_calls=31 readonly=1 outside_subtheorem_append=1

## Qualifications

- Both broad portfolio independent attempts timed out before a complete export. A Qed-only inventory, when present, records actual identities without converting those attempts into certificates.
- The errors-only candidate is a separate subtheorem that excludes every successful append; it is not an API replacement and does not close the general function.
- Typed packed/byte casts, memcpy contents/frame/initialization and allocator modeling remain explicit. No installed model changes, Bytes evidence, successful helper substitutes or output-initialization bridge.
- Original public declaration remains weak in Frama-C preprocessing. Candidate C/H texts match, but definition TUs use the definition contract, and body-absent public callers use the matching private prototype. Native GCC consumes its selected original/candidate header. Merged-declaration warnings are retained; duplication was an early unconfirmed explanation, not a finding.
- Full client/server strict builds reported unused-parameter warnings and failed under -Werror. Public caller WP is diagnostic, with existing helper/initialization and Why3 translation failures; no ordinary public-caller native execution is claimed.
- Initial From commands used unsupported -from-callwise and failed. Fresh refined Eva uses supported -deps/-show-indirect-deps/-from-verify-assigns. These are finite-context observations; the candidate proposes no explicit general From clause.
- The initial runtime-control executable failed strict compilation because it included unrelated uninitialized-data formal fixtures. Its five runtime cases were skipped, then attempted only in the fresh controls-only fixture; no warning suppression.
- Initial identity writer and false-post clause-order failures remain archived. Rejected/empty/nonzero exports and Dead successors are nonpositive. Candidate-only runtime controls are not claimed for both source variants.
- Baseline has an empty SDK fingerprint. Every separate setup/formal/native phase has a contemporaneous full SDK/share capture. Historical wrapper schema wording does not negate these captures.
- An exploratory console CSV inspection lacked a dedicated reader freeze; it is explicitly separate from the recorded final validator and supplies no final counts.
- Native tests are finite observations in this fixed x86_64 profile. Both proposed indeterminate-copy positive builds failed strict GCC maybe-uninitialized diagnostics and did not execute. The live Eva/combined context is separate and creates no general initialized-output guarantee. Three controls diagnosed invalid access; tail overrun and identical-range overlap returned zero and are ineffective native controls.
- No claim of externally reachable exploitability, callback/backend coverage, new production defect or current universal certificate.

## Replay and integrity

Use the fresh baseline runner with an explicit fresh --out, then capture_native_sdk.py with --baseline, --assets, --child-out and --out to wrap the selected run_append.py or run_scope.py command (--run, --assets, --out, --phase). Every phase uses one analyzer/prover, 120-second substantive wall limits and one-second prover limits. Baseline diagnostics use 15 seconds. Select the corresponding original, matched, broad-final or errors-only-fixed asset version; do not replace failed historical versions. The initial maps, scope maps, source differences and all actual commands are retained locally.

The read-only final validator accepts --baseline, repeated --phase, --assets and a fresh --out. It does not rerun proofs/tests or modify inputs, accepts genuine solver-result variance, and rejects duplicate goal identities, mismatched passed/verdict booleans or changed captured input hashes. Postprocessing itself has a recorded before/after input capture. Replay native controls as the recorded candidate-only schedule; inspect actual diagnostics rather than assuming every nonzero exit is effective.

The annotation patch is against the repaired captured dirty baseline. The source archive and result identify exact hashes. All installed 751 model/driver/header files and all 32,376 SDK files were captured in every separate analysis/native phase. Generated profiles, Why3 configuration, tools, complete command files, reports, controls and failures are retained. New refinements also bind actual file arguments, including loaded fresh Eva states, before and after each command.

The relevant 31 policy and 15 feature tests ran after the proof/native freezes. Existing capacity-wrap repair is reconciled with fixes/dhcp-runtime-boundaries-20261228; no new implementation defect is claimed. Next reserved work is repaired dhcpv6AddOption/dhcpv6AddSubOption in the same private snapshot.

## Missing-requirement control audit

- proof-01/badCountRead: requirement did not close; not a proof of its negation.
- proof-01/badCountInit: requirement did not close; not a proof of its negation.
- proof-01/badTail: requirement did not close; not a proof of its negation.
- proof-01/badPayload: requirement did not close; not a proof of its negation.
- proof-01/badPayloadInit: requirement did not close; not a proof of its negation.
- proof-01/badCopyOverlap: requirement did not close; not a proof of its negation.
- proof-01/badCountWrite: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badCountRead: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badCountInit: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badTail: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badPayload: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badCopyOverlap: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badCountWrite: requirement did not close; not a proof of its negation.
- broad-final-proof-01/badMessageBase: requirement did not close; not a proof of its negation.
- broad-final-proof-01/admittedIndeterminatePayload: admitted case in broadened candidate, not an exclusion control.
- errors-proof-01/badCountRead: requirement did not close; not a proof of its negation.
- errors-proof-01/badCountInit: requirement did not close; not a proof of its negation.
- errors-proof-01/outsideAppend: requirement did not close; not a proof of its negation.
