# UDP callback-dispatch handoff

C-only guarded metadata/unbound behavior, PORT_UNREACHABLE result and no-write/dependency proposal in measured20-slot MIB-disabled profile. Selected proofs and finite callbacks are explicitly separate; no general API, lifetime or termination certificate.

Reviewed, accepted and certified are false. Bodies/helpers/public headers/models remain unchanged. One checked loop refinement was attempted.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-invoke-rx-callback.json` SHA256 `fcb8a674db305b190c86abf19b3dbd0564828e5410970b32b061e4acdee091ee`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-invoke-rx-callback.patch` SHA256 `a1544abf7cc32e4c76d875f583a7579475f5238e3a2363b3b6b4d2aaab6d39d4`.
Detailed scope/replay `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/final01-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-full | True | 28 / 52 | 16 / 34 |
| pilot/wp-original-full | True | 16 / 36 | 14 / 34 |
| pilot/wp-target-unbound | True | 8 / 13 | 0 / 0 |
| pilot/wp-target-posts | True | 0 / 2 | 0 / 0 |
| pilot/wp-target-frames | True | 8 / 12 | 0 / 0 |
| pilot/wp-false-unbound | True | 8 / 13 | 0 / 0 |
| pilot/wp-missing-callback-init | True | 28 / 52 | 16 / 34 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| pilot/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| pilot/wp-helper-udpRegisterRxCallback | True | 70 / 71 | 21 / 22 |
| pilot/wp-helper-udpUnregisterRxCallback | True | 61 / 64 | 21 / 23 |
| pilot/wp-actual-caller | False | 0 / 0 | 0 / 0 |
| pilot/wp-actual-caller-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-unbound-fixtures | True | 14 / 20 | 0 / 0 |
| pilot/wp-matching-fixtures | True | 14 / 23 | 0 / 0 |
| pilot/wp-actual-callback-fixtures | True | 31 / 48 | 3 / 3 |
| formal/wp-target-full | True | 61 / 73 | 24 / 35 |
| formal/wp-original-full | True | 16 / 36 | 14 / 34 |
| formal/wp-target-unbound | True | 31 / 31 | 0 / 0 |
| formal/wp-target-posts | True | 2 / 2 | 0 / 0 |
| formal/wp-target-frames | True | 16 / 16 | 0 / 0 |
| formal/wp-false-unbound | True | 31 / 31 | 0 / 0 |
| formal/wp-missing-callback-init | True | 59 / 73 | 23 / 35 |
| formal/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| formal/wp-helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| formal/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| formal/wp-helper-udpRegisterRxCallback | True | 70 / 71 | 21 / 22 |
| formal/wp-helper-udpUnregisterRxCallback | True | 61 / 64 | 21 / 23 |
| formal/wp-actual-caller | False | 0 / 0 | 0 / 0 |
| formal/wp-actual-caller-requirements | False | 0 / 0 | 0 / 0 |
| formal/wp-unbound-fixtures | True | 14 / 20 | 0 / 0 |
| formal/wp-matching-fixtures | True | 14 / 23 | 0 / 0 |
| formal/wp-actual-callback-fixtures | True | 31 / 48 | 3 / 3 |
| formal/wp-loop-flow | True | 15 / 16 | 0 / 0 |
| formal/wp-false-posts | True | 2 / 3 | 0 / 0 |
| combined/emptyTable-target | True | 9 / 10 | 0 / 0 |
| combined/emptyTable-caller | True | 0 / 2 | 0 / 0 |
| combined/otherInterface-target | True | 13 / 14 | 0 / 0 |
| combined/otherInterface-caller | True | 1 / 3 | 0 / 0 |
| combined/oneMatch-target | True | 35 / 36 | 0 / 0 |
| combined/oneMatch-caller | True | 2 / 4 | 0 / 0 |

Schedules overlap and cannot be summed. Missing/failed/empty exports remain nonpositive. Pilot/refinement/combined/native are distinct scopes.

| Finite context | Kind | Status counts |
|---|---|---|
| pilot/eva-scoped-emptyTable | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-emptyTable | from clause | {"Valid": 1} |
| pilot/eva-scoped-otherInterface | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-otherInterface | from clause | {"Valid": 1} |
| pilot/eva-scoped-missingCallbackInit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-missingCallbackInit | from clause | {"Dead": 1} |
| pilot/eva-scoped-missingBoundInterface | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-missingBoundInterface | from clause | {"Dead": 1} |
| pilot/eva-scoped-nullInterface | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullInterface | from clause | {"Dead": 1} |
| pilot/eva-false-emptyTable | assigns clause | {"Valid": 1} |
| pilot/eva-false-emptyTable | from clause | {"Valid": 1} |
| pilot/eva-missing_callback_init-missingCallbackInit | assigns clause | {"Dead": 1} |
| pilot/eva-missing_callback_init-missingCallbackInit | from clause | {"Dead": 1} |
| formal/eva-scoped-emptyTable | assigns clause | {"Valid": 1} |
| formal/eva-scoped-emptyTable | from clause | {"Valid": 1} |
| formal/eva-scoped-otherInterface | assigns clause | {"Valid": 1} |
| formal/eva-scoped-otherInterface | from clause | {"Valid": 1} |
| formal/eva-scoped-missingCallbackInit | assigns clause | {"Dead": 2} |
| formal/eva-scoped-missingCallbackInit | from clause | {"Dead": 1} |
| formal/eva-scoped-missingBoundInterface | assigns clause | {"Dead": 2} |
| formal/eva-scoped-missingBoundInterface | from clause | {"Dead": 1} |
| formal/eva-scoped-nullInterface | assigns clause | {"Dead": 2} |
| formal/eva-scoped-nullInterface | from clause | {"Dead": 1} |
| formal/eva-false-emptyTable | assigns clause | {"Valid": 1} |
| formal/eva-false-emptyTable | from clause | {"Valid": 1} |
| formal/eva-missing_callback_init-missingCallbackInit | assigns clause | {"Dead": 1} |
| formal/eva-missing_callback_init-missingCallbackInit | from clause | {"Dead": 1} |
| combined/emptyTable-target | assigns clause | {"Valid": 1} |
| combined/emptyTable-target | from clause | {"Valid": 1} |
| combined/emptyTable-caller | assigns clause | {"Valid": 1} |
| combined/emptyTable-caller | from clause | {"Valid": 1} |
| combined/otherInterface-target | assigns clause | {"Valid": 1} |
| combined/otherInterface-target | from clause | {"Valid": 1} |
| combined/otherInterface-caller | assigns clause | {"Valid": 1} |
| combined/otherInterface-caller | from clause | {"Valid": 1} |

Native: four positive processes each MATRIX128/MUTATION4/API_CALLS4/READONLY1/LAST_FREE1;14 negative processes. API_CALLS4 means two dispatcher calls among four API operations. Actual callback mutations and last-slot versus early-slot freeing remain finite ABI observations. Captured policy31/feature15 passed.

Sealed 488 assets / 1500 raw files / 16 input manifests / 38 reports. Rehashed 11270 prior artifacts.

Limitations:
- C-only guarded unbound behavior; public H unchanged, all metadata requirements unchanged by loop refinement. Native and formal profile has20slots/MIBsdisabled; enabled-MIB frame is outside this candidate.
- Selected behavior/post/frame schedules have zeroRTE and overlap. Full/runtime/loop variant/callback/helper/caller obligations remain separate, with unsupported valid_function/Missing calls/void-object warnings preserved.
- Register/Unregister public H declares definition-contract import after NetContext completeness; it does not carry matched clauses. GetLength/At/endian C/H remain unchanged.
- Finite actual-body Eva is separate from modular caller WP. Inactive no_application posts on matching contexts are not runtime return values.
- Global terminates false/exits true gives no termination/no-exit theorem; loop-flow statuses do not imply arbitrary callbacks return.
- Native evidence is bound to initial annotations. Later executable token/preprocessing identity does not validate new loop annotations.
- No new production/model fixes, providers, initialization bridges or universal ownership/lifetime theorem.
- Full target61/73 with24/35RTE is incomplete; selected unbound/post/frame and loop schedules overlap and cannot close missing runtime or callback guarantees. All14 behavior invariant obligations passed; global variant decrease remains open.
- Ordinary udpProcessDatagram full and requirements schedules time out without JSON; no synthetic inventory or universal caller closure.
- Inherited false-unbound selections do not include the named false post and are insensitive. Named false-post2/3 and Eva own-exit observations are distinct controls. Missing initialization outcomes retain Invalid/Unknown and loop-entry dependencies.
- Actual six application callbacks are finite fixture bodies, not successful replacements. General callback targets, function-pointer/void-object model checks, ownership, initialization and lifetime remain unresolved.
- Native evidence is bound to initial annotations, captured compiler/ABI and measured MIB-disabled profile. Later token identity is not native validation of loop annotations. Matched header/lifetime controls are not all excluded by unconditional candidate entry requirements.
- Initial native header discovery omitted two system headers; both were captured before compilation/program execution. Actual-M coverage is not exhaustive SDK/runtime capture.
- Setup failures and auxiliary tool-transcript-only provenance are retained. Historical UDP saved-state diagnostic overwrite remains explicitly qualified in its immutable prior handoff; no saved states are reused here.
- Only private annotations/tools changed; no new confirmed production defect or source/model repair.

Portable replay:
- Initial/refined formal `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/formal01-assets/replay.py` and `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/formal02-assets/replay.py` with their own schedules/assets and fresh baseline.
- Actual-build headers `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/native02-tools/capture_headers.py` and native `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/native02-tools/replay_native.py` use pilot views/native02-assets.
- Separate fresh-source combined `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/combined01-assets/replay_combined.py` uses final views.
- Explicit phase/plan/capture validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/final01-tools/validate.py`, expectations `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-invoke-rx-callback/final01-tools/expectations.json`; actual invocation/argv in PUBLICATION_PLAN.json.

Next eligible preparation: udpProcessDatagram, then udpSendBuffer, subject to current queue deduplication. No earlier helper proof is inherited.
