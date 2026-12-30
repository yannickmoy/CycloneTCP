# DHCP client InitReboot and Bound investigation

Reviewed, accepted and certified remain false. Broad prefix-only diagnostics remain separate from one explicit quiet-domain candidate; neither general API, ordinary dispatcher nor complete dependency chain is certified. Production executable tokens are unchanged.

InitReboot reads running, then guarded interface/link. Its active path uses the existing functional range wrapper, samples time into configStartTime, clears timeoutEventDone and calls actual ChangeState. Bound always samples the actual volatile clock before even the infinite-T1 guard and does not check running. Finite T1 converts seconds strictly below2147483 to milliseconds, otherwise saturates to2147483647; wrap and captured signed time comparison are retained. ChangeState takes another clock sample, writes timestamp/timeout/retry/state and may unlock, reread callback/interface, invoke it and relock a reread netContext. Address formation still needs a valid context even when no-RTOS mutex bodies are empty.

Worker broad results were InitReboot24/31 (RTE9/13) and Bound25/27 (RTE10/12). The single distinct quiet domain admits stopped/link-down InitReboot or infinite-T1 Bound and adds global termination/no-exit/assigns-nothing, yielding43/43 (RTE13) and39/39 (RTE12). Original guarded storage requirements remain; no extra initialization, writable whole object, separation or entry/exit clock equality is introduced. Legitimate finite-future readonly Bound is excluded by this theorem, with a separate native witness retained. Actual source clock body is unchanged; its explicit read-only result dependency contract and two no-RTOS mutex contracts are checked rather than inferred from unannotated originals.

Direct quiet fixtures yielded12/12,16/16,9/9 and11/11. Quiet Tick fixtures remain4/9 each and dispatcher2/14. ChangeState5/24, functional range wrapper20/21 and broad caller gaps remain separate. Existing RNG dependencies concern functional call correctness only. Broad active NULL-context/callback/lifetime holes are admitted; four actual Typed-union warning invocations and the clock-local initialization obligation remain visible. Finite Eva can retain INIT or RENEWING despite an entry clock value because the actual clock is volatile. Fixture callback mutation proof is not an arbitrary callback theorem.

Native original/candidate matrices each perform3320 checks:19InitReboot,633Bound,938clock observations,190callback/unlock/relock,4actualTick,367quiet and285active calls. Actual entry instrumentation writes actual volatile systemTicks before the unchanged clock body; distinct samples are observed, with instrumentation outside production frame claims. Active native cases lie outside quiet formal contracts. Seven sanitizer and five abort controls run on the candidate only. Formal invalid-callback input also has a NULL lock context; the native callback control isolates the callback with valid lock storage. There is no OOM or resource theorem. The first native build's missing debug.h trace guard and missing executions remain rejected history; the correction adds only that include.

All40 worker WP schedules export nonempty unique identities;54 full seven-field CSVs and14 finite Eva/From sets are retained. False-post, separation and threshold controls remain distinct. Historical161argv includes27 rejected native commands; fresh replay executes134argv in five phases. All751 share files and32376 SDK files are captured before/after each separate parse/proof/native phase from its start. Initial diagnostic baseline has no SDK capture. The1529-file seal,16576 prior files,748 pre-refinement files,2282 production C/H comparisons, exact source-order/parsed-contract audits and2286-file unused native-marker byte scan are preserved.

Existing helper C/H differences are explicit. Parsed declarations/definitions compare exact signatures, kinds and adjacent contracts; physical printed-source line numbers are retained separately. No initialized-return bridge, installed-model change, provider substitution, raised substantive limit, synthetic inventory or combined numerator is used.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/proofCallback | 13/18 | 0/0 |
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | 11/28 | 0/0 |
| primary/range-wrapper | 20/21 | 1/2 |
| primary/proofLinkDown | 11/15 | 0/0 |
| primary/ordinary-dispatcher | 2/12 | 0/3 |
| primary/independent-dhcpClientStateInitReboot | 24/31 | 9/13 |
| primary/locks | 12/12 | 2/2 |
| primary/dhcpClientStateInitReboot-false-post | 0/1 | 0/0 |
| primary/fixture-callback | 11/11 | 5/5 |
| primary/proofFinite | 9/14 | 0/0 |
| primary/proofInfinite | 4/8 | 0/0 |
| primary/saturation | 3/3 | 0/0 |
| primary/proofStopped | 7/11 | 0/0 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/proofActive | 14/20 | 0/0 |
| primary/deadline | 2/2 | 0/0 |
| primary/state-helper | 5/24 | 3/20 |
| primary/proofTickInfinite | 4/9 | 0/0 |
| primary/proofTickStopped | 4/9 | 0/0 |
| primary/false-threshold | 0/1 | 0/0 |
| primary/independent-dhcpClientStateBound | 25/27 | 10/12 |
| primary/dhcpClientStateBound-false-post | 0/1 | 0/0 |
| primary/admitted-forward | 7/12 | 0/1 |
| bounded/proofInfiniteSparse | 11/11 | 0/0 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/missing | 16/33 | 0/0 |
| bounded/proofLinkDown | 16/16 | 0/0 |
| bounded/ordinary-dispatcher | 2/14 | 0/3 |
| bounded/independent-dhcpClientStateInitReboot | 43/43 | 13/13 |
| bounded/dhcpClientStateInitReboot-false-post | 0/1 | 0/0 |
| bounded/proofInfinite | 9/9 | 0/0 |
| bounded/proofStopped | 12/12 | 0/0 |
| bounded/clock-helper | 2/2 | 1/1 |
| bounded/proofTickInfinite | 4/9 | 0/0 |
| bounded/excluded-forward | 16/20 | 0/1 |
| bounded/proofTickStopped | 4/9 | 0/0 |
| bounded/false-threshold | 0/1 | 0/0 |
| bounded/independent-dhcpClientStateBound | 39/39 | 12/12 |
| bounded/dhcpClientStateBound-false-post | 0/1 | 0/0 |

Only nonempty exported JSON schedules count as proof evidence. Broad and quiet domains remain separate; complete quiet target schedules do not close ordinary callers, active paths or helpers. Actual volatile samples and callback rereads remain explicit, with no clock equality or initialized-value bridge.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
