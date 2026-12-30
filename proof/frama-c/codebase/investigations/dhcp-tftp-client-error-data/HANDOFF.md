# TFTP ERROR send and DATA receive investigation

The selected functions are `tftpClientSendErrorPacket` and `tftpClientProcessDataPacket` in the captured `tftp/tftp_client_misc.c`. This is a private source-bound investigation; reviewed, accepted and certified remain false. The historical ProcessData no-retransmission theorem is not a general provider for this batch. Original executable bodies and enabled features are preserved.

## Reached accesses and candidate domains

SendError measures `errorMsg` before touching the context. Strings of length at least 512 return the actual parameter error with an unused context, including NULL or readonly storage. An accepted string is copied only after the header writes; the function measures the live string again before storing packet length, calls the real socket sender, samples the real volatile clock and resets retries after a normal return. The candidate separates the rejected branch, a separated-source NULL-socket behavior, and explicitly unclosed alias/active-socket behaviors. It does not impose a global separation requirement that would discard legitimate aliases. Header writes can create an earlier NUL in an aliased source. Entry length is therefore not a general post-copy length theorem. Overlapping strcpy and invalid active socket values remain admitted candidate-domain holes, not successful rejected-input controls or external reachability findings.

ProcessData's length-below-four branch does not access the context or packet in the measured trace-disabled profile. Other paths read state, conditionally TID and block, and write only the accepted transition fields. RRQ acceptance writes TID before state/length/position; ACK acceptance retains TID. A matching ACK TID with a wrong block invokes the actual retransmission helper. The candidate keeps that branch and its general active-backend boundary; it is not merely the older no-retransmission scope. It requires writable fields only for reached writes and does not invent a 512-byte bound on a length that the function merely stores. Short, ignored-state, wrong-port, readonly retry and partial-initialization cases remain distinct.

## Helpers, callers and model boundaries

Nine source-bound interfaces are resolved and consumed in matched C/header views. Existing canonical `ipCompAddr` and `swapInt16` clauses are retained. The copied NULL-socket helper dependency revision remains a candidate and is independently rerun. Actual retransmission, IP comparison, no-RTOS locks, clock and socket bodies are available to Eva; modular WP retains unproved helper domains explicitly. Behavior-selected NULL-socket assigns/ensures exports do not establish the sender's active-backend memory or termination obligations. Packed-byte views, IP unions, libc string/memory specifications and missing transport bodies remain explicit model/dependency boundaries.

The ordinary `tftpClientProcessPacket` caller is retained, including its real IP comparison and DATA/ACK/ERROR dispatch. A bounded DATA dispatch fixture does not establish every dispatcher path. No ordinary internal production caller of SendError was found; its API fixtures are labeled direct entries. Native excluded transport implementations abort rather than supplying a successful return or frame.

## Finite native observations and controls

The fixed native plan uses original and annotation views separately, actual libc and actual no-RTOS helpers. Error codes and DATA blocks span all 16-bit values with coupled lengths; this is not a Cartesian product of all inputs. Explicit size boundaries, readonly/unused inputs, sparse contexts, alias-prefix mutations, unsupported socket errors and ordinary dispatcher contexts complement those loops. Native single-thread volatile samples are observations, not clock-equality premises in formal contracts.

Candidate-only controls distinguish excluded storage/string inputs, admitted invalid socket/overlapping-copy inputs, and deliberately false return/capacity/TID/entry-length oracles. Each observed fault must be bound to the actual first diagnostic, source statement or libc call site, width and object/copy geometry. The closed recorded native reader verifies 393,266 checks in each original/candidate view, with 65,536 Error cases and 262,152 Data cases plus the separately listed boundaries. All 15 candidate-only controls are source-bound: 8 excluded inputs, 3 admitted candidate-domain witnesses and 4 false oracles. The short block READ2 starts at offset 2 of a 3-byte allocation, while the separate invalid-address report is offset 3. The libc strlen interceptor reports READ2 at the end of a 1-byte region; that report is not an inferred machine-load start. The strcpy interceptor reports overlapping 11-byte ranges shifted by 1 inside the same context. First fault frames/source hashes, ordinary top frames versus libc call sites, and object-relative geometry are retained separately. Native controls do not establish a general callback or backend theorem.

## Preparation history and provenance

The original fixed-15-second baseline timed out on both targets and has no SDK fingerprint. Every separate setup/import/proof/native phase prospectively captures installed shares, full Frama-C/Why3/Qed/plugin runtime, compiler and Python trees, transitive linked tools and native SDK inputs. This declared scope is not a whole-host guarantee.

All 58 setup commands pass, with 28 whole/source-unit body comparisons, four original global-initializer comparisons and nine matched C/header contracts. The first import preserves the generated-anonymous-field rejection. The second successfully parses the source-bound projected sidecar but its comparison wrongly reapplies projection to a printed anonymous sizeof type. The third preserves a narrower scalar typedef sizeof mismatch. A recorded read-only check then matches all nine interfaces using exact parsed typedef/composite witnesses; the fourth fresh import successfully consumes them. No target clause, body, model or input domain changed during these preparation corrections. Raw normalized and projected sidecars, projection edits, actual parser commands and failed statuses are retained.

Full seven-column CSV rows, including literal continuations and duplicates, remain available. Only successful nonempty WP exports supply goal counts; failed or empty exports are nonpositive diagnostics. Independent results, finite Eva/From contexts, modular obligations, unrelated Dead paths and native observations stay separate. Canonical project integration and invalidation of other consumers remain coordinator-owned and pending.

## Initial assessment and one dependency revision

The fixed initial assessment exports 24 successful nonempty WP schedules and 10 incomplete attempts. Independent SendError is 69/95; ProcessData is 151/152 with `retry_null_assigns_normal_part12` open. These are candidate-contract-relative Typed results. The actual retransmission helper is 49/61 and IP comparator 87/91, so neither is a closed provider. The 1166/1166 NULL-socket helper partition selects behavior assigns/ensures only, omitting default RTE/global termination obligations. Neither false post closes (0/9 split pieces).

The missing-requirement control group and eight local Data modular/combined schedules abort with `Undefined array-size (uint8[])`; the unsupported Error modular caller times out. The same translation failure occurs with manual packet-field initialization, so no aggregate-initializer-only correction was made. These missing exports are not successful controls or caller coverage. Finite Eva/From evidence remains separate from WP translation failures.

Eva's initial 9 Unknown From occurrences expose a specific missing indirect length dependency in the accepted RRQ/ACK grouped outputs (including their finite ordinary dispatcher occurrence). The separate RRQ TID clause already includes that dependency and is Valid. The only substantive revision adds `indirect:length` to those two grouped From clauses. It preserves direct length, all guards, pre/postconditions, input domains, native fixtures, eight other interfaces and every executable token. No volatile clock equality, initialization bridge, stronger precondition or helper guarantee is added. The initial 1,893-file seal remains immutable. Fresh final independent and saved-Eva combined checks use the same final imported snapshot; earlier assessments are not promoted to that final pass.

The initial native run is preserved. Later source review found its alias-packet fixture forms a pointer by subtracting 2 from the block subobject. Enclosing storage does not validate that subobject pointer arithmetic; this case is not portable C validation and the initial run is not a general C certificate. A fresh native-only successor derives the pointer from the enclosing context plus the actual offsetof difference, with a compile-time nonnegative-offset check. The target/helper source bodies, formal callers and all other native scenarios/oracles remain unchanged. Exact C/H views and whole/unit native preprocessing identities bind both phases; the final reader records each separately. Packed-member projection and measured little-endian layout still limit the corrected alias observation. Formal identities stay snapshot-specific. Excluded native backends abort and supply no successful transport effects.

The final read-only Eva inspection initially rejected an unsupported `--tools` argument (exit 2, unchanged inputs, no child output). The unchanged reader then ran once with its supported arguments. No Eva, WP or native phase was repeated for this reporting error. Exact failed/successful reader records remain in the archive. Final Eva completes all 12 entries; its relevant From audit reports 18 Valid occurrences, including the 9 previously Unknown dependencies. The Error payload-copy post remains Unknown, so dependency closure is not full functional closure.

The first lexical consumer census was complete, but its handwritten selected-consumer label incorrectly named ProcessAckPacket as a retransmission caller. The preserved successor binds the actual references to ProcessDataPacket and ProcessEvents function spans and removes that label. Both census records and exact reporting-only diff remain; no analysis or native program was repeated for this correction.

## Recorded final outcomes

- `tftpClientSendErrorPacket`: independent 69/95 exported goals Valid.
- `tftpClientProcessDataPacket`: independent 151/152 exported goals Valid.

Final context schedules:

- `proofErrorRejected-combined`: 21/30.
- `proofErrorNull-combined`: 32/33.
- `proofErrorAliasPrefix-combined`: 43/53.
- `proofErrorUnsupported-combined`: 43/53.
- `proofDataShort-combined`: 56/57.
- `proofDataIgnored-combined`: 56/57.
- `proofDataRrq-combined`: incomplete/nonpositive.
- `proofDataAck-combined`: incomplete/nonpositive.
- `proofDataRetryNull-combined`: incomplete/nonpositive.
- `proofDataRetryUnsupported-combined`: incomplete/nonpositive.
- `proofPacketDispatch-combined`: 56/59.
- `proofSocketNull-combined`: 630/630.

Raw counts and controls are in the result and read-only validator, including all incomplete attempts and model warnings. From occurrences by phase: `{"assess-eva": {"Unknown": 9, "Valid": 17}, "assess-wp": {"Unknown": 3, "Valid": 10}, "final-eva": {"Valid": 26}, "final-native": {}, "final-wp": {"Valid": 13}, "initial-native": {}}`. They are not independent coverage counts. First tests in this package:31 policy +15 feature, both passing.

Paths: reusable runners `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-error-data`; contract templates `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/contracts/packages/tftp-client-error-data`; final evidence `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-error-data`; validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-error-data/validate_final_v3.py`. All commands, dependencies, exact snapshots and reports are hash-bound.
