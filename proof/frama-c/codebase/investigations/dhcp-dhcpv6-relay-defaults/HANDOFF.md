# Repaired-snapshot DHCPv6 relay-defaults investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Retained contracts and actual source are revalidated afresh; union-model warnings prevent general proof acceptance.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | 40/41 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/modular-callers | 80/81 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/combined-proofRelayUnwritten | 9/9 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/combined-proofRelayOverwrite | 14/14 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/combined-proofRelayRepeat | 9/9 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/combined-proofRelayUnwritten-unrolled | 13/13 | Typed union-model diagnostic; target/caller scope separate |
| proof-01/false-target | 0/1 | negative control; inspect named clauses |
| proof-01/missing-requirements | 10/12 | negative control; inspect named clauses |

## Native observations

- native-01/original: calls=157978 checks=2369667.
- native-01/view: calls=157978 checks=2369667.

## Scope and limitations

This fresh repaired-snapshot run retains the exact existing dhcpv6RelayGetDefaultSettings definition/header contract and three loop invariants. All six source/header pairs, including actual Common no-RTOS and DHCPv6 constant units, are byte-identical between original and candidate views and the current snapshot; native preprocessing bytes and executable tokens match. The annotation patch is deliberately empty. Historical 40/41 and finite native results are not transferred. The active profile enables IPv6 and DHCPv6 relay, uses eight client slots, stack500 and no-RTOS task parameters. Other RTOS layouts and arbitrary macro configurations remain outside this measured profile.

The contract requires writable settings and count representability, with no old settings initialization, pointer-pointee validity or separation requirement. The target copies actual OS_TASK_DEFAULT_PARAMS, overrides stack size/priority, stores NULL server pointer and zero client count, clears every client pointer in a uint_t loop, and copies actual DHCPV6_ALL_SERVERS_ADDR (ff05::1:3). It makes no function call. Stored old interface pointers are never dereferenced. There is no legitimate NULL early return. The whole-object validity requirement covers all output fields; it is retained, not newly inferred from a green test.

Typed reports union-model soundness warnings on the address copy, constants and output specifications. Whole-address initialization remains a distinct obligation, and scalar/loop successes do not repair that model boundary. Actual constant definitions are supplied with WP constant initialization enabled; no synthetic object or successful helper contract is substituted. Skipped alignment/function-pointer checks and warnings in unselected functions remain raw diagnostics. A successful export is not a proof certificate or acceptance. No Bytes model, installed model edit or provider bridge was used.

Three synthetic API fixtures cover initially unwritten settings, arbitrary surrounding scalar markers and old full-width fields with live/one-past interface pointers, and repeated reset after same-address pointer values. No production call site appears outside proof/fixes: the source search finds only declaration and definition. Thus these are synthetic caller contexts, not ordinary production-call coverage. The separate ulevel9 run unrolls the fixed eight-slot loop to inspect From precision; it does not enlarge the theorem or validate the union model. Complete raw seven-column reports preserve literal multiline fields, duplicate rows, exact target entry requirements, body/callee checks and finite From statuses. Dead paths remain separate from successful coverage.

Original and candidate native builds execute the actual initializer and link both actual constant objects. The matrix contains all3^9 NULL/live/one-past server/client pointer combinations with four scalar seams, two consecutive resets, 256 byte patterns, an initially unwritten destination, and a final same-address-pointer-value case. The oracle checks explicit network-order ff05::1:3 bytes, all default fields, every byte outside permitted field writes and the full neighboring interface object. Padding inside the assigned task/address aggregates is deliberately not constrained. These are finite host observations, not proof of all heaps or the memory model.

Three candidate-only runtime controls deliberately violate writable settings: NULL, one-byte allocated destination and real read-only mmap storage. Each is bound to the first actual task assignment, source hash/line and actual sanitizer signal or access geometry. The short store's access begins at offset0 while the reported first invalid byte is offset1; access width is recorded from the report. The read-only signal reports a WRITE but no width. These are excluded-domain controls, not valid-input production defects or external-reachability claims. The formal readonly-const fixture may expose model writability limitations; its call requirements and successor goals are reported without treating native failure as a formal proof.

Initial GCC fixture syntax rejected two marker locals used only inside ACSL. The preserved primary-fixed copy adds only explicit discarded-value casts; the production sources, contracts, native fixture and proof schedules are unchanged. Only the affected fixture parse and two strict syntax checks were repeated. Whole production-unit -Wall/-Wextra/-Werror syntax and separate format/type checks pass in this snapshot. A preexecution reader draft had a missing whitespace syntax error, preserved before correction. The first metadata reader launcher also failed before child execution because its parent directory was missing; its exact log is retained, then the unchanged invocation ran after creating that directory. Neither event is a proof/native retry.

Every separate setup, corrected-fixture setup, proof and native phase starts with a full source/header/config/tool/751-share and 32,376 SDK capture, with exact argv and equal before/after hashes. The15s automatic baseline has no SDK fingerprint. Enumerated roots are not a whole-host/dynamic-library/Python-module freeze: libc is pinned, but libm/loader are not comprehensively captured. The legacy no_retroactive_primary_or_parse_capture schema is retained although each separate phase is wrapped from its start. All original failures, generated source/config, actual command inputs and current model hashes remain source-bound.

No new implementation defect or code repair is claimed. The dedicated findings reconciliation classifies union/init/From obstacles as proof/model limitations and invalid writable-storage controls as outside the retained domain; it points to the project's fixes directory without manufacturing a new production finding. No substantive contract refinement was used. This local handoff is self-reviewed only; reviewed, accepted and certified remain false for coordinator integration.

## Runtime controls

- native-01/negative-null: excluded writable whole-settings storage requirement; first intended memory site matched=True; reported width=None.
- native-01/negative-short: excluded writable whole-settings storage requirement; first intended memory site matched=True; reported width=16.
- native-01/negative-readonly: excluded writable whole-settings storage requirement; first intended memory site matched=True; reported width=None.

## Formal controls

- proof-01/false-target: named 0/1, aggregate 0/1; false property did not close; partial Valid split goals are not a false theorem.

## Replay

From CycloneTCP use run_baseline.py --assets --out for a fresh15s diagnostic profile. primary/run_relay.py provides the preserved original setup; primary-fixed/run_relay.py --run --assets --out --phase fixture-setup/proof/native provides the corrected caller setup and substantive sequence. Each phase runs under capture_native_sdk.py with the full task as outer --assets and fresh outputs. Fixed120s wall/1s prover/par1; no old saved state transferred. All finite Eva fixtures use program entry; the separately named unrolled context uses ulevel9.

Read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and fresh --out, checks all raw ordered argv/unique nonempty goals/boolean verdicts/full seven-column CSVs/native source first sites and allows solver variance without rerunning analysis or tests. First31policy/15feature tests ran after substantive closure. All15 prior local seals and the initial evidence seal were rehashed. No new source or model patch was installed.
