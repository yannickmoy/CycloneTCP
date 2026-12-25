# Random-data helper and wrapper

[Evidence](net-random-data-results.json), [annotation patch](net-random-data-annotations.patch).

**Independent WP closes 70/70 goals for netGenerateRandData and 18/18 for netGetRandData**, including 22 and 4 runtime/initialization checks. The bit helper passes 118/118 and no-RTOS locks/mutexes 12/12. Both targets remain unregistered because caller and dependency review is incomplete.

The contracts retain the full size_t length domain and impose no separation requirement. Positive lengths require valid output bytes, a valid context and initialized 36-byte state/entropy. The helper accepts NULL context/output at zero length. The wrapper still requires a valid context and initialized full-signed running flag at zero because it reads running. Only state and output bytes may change; outputs and state are initialized on return. A conditional postcondition preserves an already-initialized running field without requiring it for helper callers. This is a safety/termination/initialization/frame investigation, with no randomness quality or security-strength claim.

Output may overlap state, entropy, running or other context bytes. The loops retain those cases. A proved byte-address partition states that each output byte is either separate from the state array or equals one of its 36 bytes. This exposes preservation of initialized bytes across the bit-helper call. Adding conditional running-initialization invariants/postcondition closes the wrapper's later running read. No executable C, axiom, installed model or input-domain restriction was introduced.

The first independent attempts were 62/64 and 17/18. The first isolated partition candidate passed 65/65. After the running-preservation specification, the ordinary dry-script helper run was 69/70, with only byte_state_partition unresolved. A fresh complete script-init replay passes 70/70; its saved Z3 result is valid. The wrapper-profile helper replay also retains 69/70; the complete helper proof uses the identical configuration and actual source contract, with no competing imported contract for either data or bit generation. These distinct attempts are not silently relabeled.

The bit helper's first full and assertion-subset replays timed out without usable reports. Trying SMT before the existing checked split closes 118/118. The one promoted signed-shift split has exactly two Qed-valid children. A separate four-part diagnostic preserves failed feedback-bound attempts alongside successful 5 shift,74 other RTE and 31 non-assertion goals; those partial runs do not replace the complete 118-goal proof. Negative control removes the separated alternative from the partition and asserts every output byte is inside state: the false claim is rejected. Empty mutex no-RTE exceptions are explicit.

The data-helper caller closes 32/33 supplemental goals, with 112 Valid, ten Partially proven and one Unknown selected properties. Its overlap assertion remains Unknown and dependent initialization/frame properties remain partial. The wrapper caller closes 10/10 supplemental goals, with 105 Valid and one Unknown dependency clause. All 19 caller assertions validate after WP. Helper-only contextual From clauses both validate; the wrapper context leaves one wrapper and one helper dependency clause Unknown. Computed dependencies include broadened output regions and SELF dependencies after joins. Those contextual results do not prove universal dependencies.

The variable offset and count caller loses their relation, widening the state-output region beyond the intended array in Eva. Separate 36-offset call sites with relational domains were attempted for each target, retaining all caller offsets and lengths, but both timed out at 120 seconds before report export. No partial result is accepted, and no fabricated old-output dependency was added to force validation.

ASan/UBSan pass 168981 actual calls:84491 helper and 84490 wrapper. Controls retain all 256 byte patterns, five signed running flags, three context slots and eleven disjoint boundary lengths 0,1,2,7,8,15,16,31,32,63,64. State/entropy/running aliases use full, final-byte and zero lengths. Whole-context final-byte/zero cases cover all seeds; full-context overwrites cover seeds 0,127,255 with INT_MIN running in all three slots. NULL zero-length controls are included. Actual helper and wrapper results/whole-context frames match; differing old disjoint output patterns yield equal outputs. These finite controls check delegation and frames, not an independent generator implementation.

The initial native frame checker incorrectly started at NetRandState.counter rather than its s array. The corrected offset is offsetof(NetContext,randState)+offsetof(NetRandState,s). An exhaustive repeated-length/whole-context control then timed out; the completed boundary matrix replaces repetition while retaining alias classes. Original failures/timeouts remain in the evidence.

Production token/preprocessing equality, strict native caller builds, stable hashes,31 policy tests and fourteen feature tests pass. No reviewed flag changes. Historical proofs retain their own source hashes. The maintained helper replay fixes its negative-category argument syntax and emits exactly the checked SMT-first strategy; older driver snapshots remain available.

Replay from CycloneTCP into fresh directories:

~~~sh
python 3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-random-data-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python 3 proof/frama-c/codebase/verify_net_random_data_independent.py --run FRESH --out FRESH_INDEPENDENT_HELPER
~~~

Other companion drivers are verify_net_random_data_{context,dependencies,helpers,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact failed/diagnostic argv and source views remain under out-net-random-data-next. Caller/dependency and ordinary dry-script failures are expected and remain separate from the complete independent replay.

Later source-bound update: [CoAP token generation](COAP_TOKEN_GENERATION.md) weakens only the no-RTOS netGetRandData zero-length storage requirement from writable to readable, rechecks its18goals and the full218-goal helper chain, and retains open dependency review. This historical report describes its original source hashes.
