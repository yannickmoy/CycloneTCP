# TCP event updates

The **zero-mask scope closes 771/771 independent goals**, including 132 distinct runtime properties, and 8/8 full caller goals. General signaling remains unproved because a concrete signed/unsigned alias exposes an incorrect Typed-model proof. Production sources and installed models remain unchanged.

The scoped contract retains full-width state and arithmetic fields, checks only fields actually read in each state, allows a NULL interface and an opaque LISTEN queue, and requires only `eventFlags` to be writable. It imposes no blanket separation or initialization requirement on unused event storage. The original signaling branch remains in the source, excluded by a proved assertion. This scope covers `eventMask == 0`, not all possible nonsignaling inputs.

Disabling automatic switch splitting produces 191/191 goals with exactly the same underlying property set, including all 132 runtime properties. The maintained driver uses normal splitting. Actual no-RTOS `osSetEvent` separately closes 4/4. The full caller validates 72 target preconditions, seven genuine assertions and its dependency clause; raw selected statuses are 248 Valid, 13 Dead and one deliberately false assertion. The library-entry companion recomputes Eva; initial reports are retained separately.

**524,291 ASan/UBSan calls** pass using the original function and helper, with complete Socket/interface frame checks, full-width patterns and partial/readonly inputs. No functions are omitted or trapped. Three strict callers, a rejected false postcondition, input hashes, preprocessing equality and 31 policy/15 feature tests also pass.

## General signaling model counterexample

In the configured no-RTOS backend, `OsEvent` is `unsigned int` and `bool_t` is the corresponding `int`. A CLOSED socket selects the link-down event and sets `userEvent` to the unsigned alias of `interface->linkState`. The actual helper writes one through that pointer, changing the signed field from zero to one. Native execution and actual-body Eva agree; all three caller assertions about the changed field, internal event and selected flags validate.

Typed WP instead proves that the field remains zero: 1/1 modular, 1/1 with the actual helper inlined, and **163/163 with all independent goals and RTE enabled**. These reports are counterexample evidence, not accepted proofs. Address equality is expressed using base address and offset; these runs emit no incompatible-cast, union, implicit-model-hypothesis or skipped-statement-contract warning. The parsed body contains both actual unsigned stores and no remaining helper calls or helper statement contracts.

The correct changed-value post remains 0/1 under Typed. A literal false control also remains 0/1, so this does not establish acceptance of an arbitrary contradiction. Region positive and negative attempts both abort in the existing string logic with `Attempt to load int without region`; neither produces a proof report. Earlier attempts, including a checker mistake about switch-split goal counts, remain preserved.

[Evidence and hashes](tcp-events-results.json) retain the raw reports, qualifications and annotation census. The [candidate/replay patch](tcp-events-proof.patch) is scoped and unregistered. General signaling needs a suitable verified memory model before acceptance. Toolwide unsupported alignment and function-pointer guards remain separately documented.

Replay from `CycloneTCP`, using fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_events.py --run proof/frama-c/codebase/out-net-mac-third --scope baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_tcp_events.py --run proof/frama-c/codebase/out-net-mac-third --scope zero-mask --out FRESH_ZERO
python3 proof/frama-c/codebase/verify_tcp_events_alias.py --run proof/frama-c/codebase/out-net-mac-third --baseline-run FRESH_BASELINE --out FRESH_ALIAS
python3 proof/frama-c/codebase/verify_tcp_events_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
