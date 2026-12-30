# Repaired IGMP router-port lookup

Local worker submission. reviewed/accepted/certified=false; no main source/model changes.

The final independent target schedule closes55/55, including18/18 RTE, under a guarded partial-field contract. It proves the exact first32 port mask, bounded termination and no external writes. It does not certify the full From specification or ordinary callers.

The initial51/52 schedule remains immutable. One extra invariant, `i==0 ==> routerPorts==0`, closes the empty-result postcondition; its establishment and both preservation goals are proved independently. Requirements, function posts, behavior frames, C/H contracts and executable tokens are identical across this refinement. Raw schedules are separate; no old/new aggregate is claimed.

Domain: initialized readable numPorts; for positive counts, initialized readable ports pointer and min(numPorts,32) allocated descriptors with only routerPresent initialized. Context/ports need not be writable; unused timers/context fields and zero-count ports pointer may be uninitialized. NULL context is excluded because numPorts is always read. No explicit separation assumption. Counts0,33 and UINT_MAX are admitted direct-function cases, distinct from repaired Init1..32.

Schedules:

- primary/target: 51/52, RTE 18/18
- primary/ordinary-caller: incomplete/missing export; retained
- evidence/caller-wp: incomplete/missing export; retained
- evidence/combined: 20/21, RTE 0/0
- evidence/false-wp: 51/54, RTE 18/18
- followup/target: 55/55, RTE 18/18
- followup/false-wp: 55/57, RTE 18/18
- followup/combined: 20/21, RTE 0/0

Empty From is Valid in the finite context; active From remains Unknown. The combined caller gap is the fixture initialization loop’s termination obligation, while actual target termination is independently closed. Ordinary StaticFdb callback/helper/caller preconditions remain open.

Controls: 8 reached source-bound Eva records and 2 independent named false-post rejection records; 0 ineffective records. Initial and follow-up controls are reported per phase, not merged into one proof. Exact source/alarm/return bindings and all seven CSV fields/statuses/multiplicities are in evidence.json.

Native:1448 calls per original/candidate view (2896 total), plus2 expected assertion aborts, under ASan+UBSan. All32 pulse bits, noncanonical signed bool values, counts0..33/UINT_MAX, readonly/partial empty input and input frames checked. Actual whole source is linked with unused services discarded; no backend substitutions. Initial full preprocessing is byte-identical between views, and a fresh full preprocessing check shows the refined view produces the same C input. No second native execution is claimed.

Original whole-TU strict unused-parameter rejection retained. Narrow unused-parameter nonfatal exception on whole source emits the original unrelated ForwardMessage warning; selected target syntax is fully strict.

Each substantive/follow-up and reader/audit capture explicitly includes generated config, Why3 config and consumed baseline command templates; full installed shares/native header roots and resolved analyzer/compiler/provers retained. Not a complete OS/shared-library image.

Policy31 and feature15 tests passed with contemporaneous before/after inputs. Source-bound historical pre-repair witnesses are not reused as current proof. Annotation-only patch, exact portable commands, raw outputs and fresh-output validator are in tmp/repaired-router-ports. No additional code fix identified.
