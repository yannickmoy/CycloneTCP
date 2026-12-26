# FTP passive-port selection

`ftpServerGetPassivePort` passes **135/135 independent obligations**, including73 runtime checks, using actual helper bodies. The remaining bit helper passes **121/121**, including79 runtime checks and the new initialization-preservation property. This is the FTP/TLS-enabled, no-RTOS, x86_64 profile. Production files remain unchanged and the function is not registered as fully reviewed: variable-bound dependency clauses and runner integration remain open.

The contract retains all uint16 bounds, including equal and inverted ranges, conditional field validity, unwritten inactive context/state and read-only unmodified storage. It imposes no separation between FTP and network contexts. Actual state-byte writes may overlap the FTP bounds and pointer; the return value is bounded by entry values, while the subsequent next-port update follows the original rereads. No randomness-quality or security-strength claim is made.

Seven actual wrapper/range/word/lock helpers are inlined with their annotations omitted only in proof views. The bit helper remains modular and independently checked. A universally quantified postcondition preserves already initialized uint16 cells, with matching checked loop invariants. This closes the two initialization gaps after overlapping byte writes without assuming separation. No new axiom or assumed helper lemma was added. The automatic baseline closes76/97; all earlier attempts are retained.

The corrected mixed caller passes **52/52** supplemental WP goals. Five partitioned callers pass **141/141**, all100 caller preconditions and eight genuine assertions. Eleven target dependency rows validate; four remain Unknown in the two variable-bound generated-port contexts. A separate range100..200 control passes15/15 and all three dependency rows with arbitrary state bytes, entropy and signed running values. That control does not establish all variable-bound dependencies. Raw helper initialization facts that Eva leaves Unknown are discharged by the independent121-goal helper proof. Equal/inverted contexts retain partially proved raw statuses caused by an unreachable range-loop invariant; those statuses are not rewritten.

Caller loop frames now include the entropy variable modified by Frama-C's interval builtin. Splitting value and untouched-initialization assertions closes the early caller assertion gaps. A malformed first split and all timeouts remain in the evidence. Switching to library-entry mode for the companion stage removes irrelevant global-union initializer warnings, but also triggers a fresh Eva analysis with broader synthesized global state. The original complete-application Eva report is retained separately; the combined report belongs to this library-entry rerun. The selected FTP chain reads only the explicitly initialized caller-local contexts, not those unrelated globals. Final proof logs have no union warning, implicit memory-model hypothesis or skipped inline statement contract. Frama-C's unsupported alignment/indirect-call guard warnings remain; this selected call chain contains no indirect call.

**272,643 ASan/UBSan calls** pass against original production bodies, including all uint16 port values across four ranges, boundary and running/state patterns,256 overlapping context allocations, and read-only/partially initialized controls. These are delegation, frame and arithmetic checks, not an independent proof of the generator algorithm. Twelve strict native callers, false target/helper postcondition controls,31 policy and15 feature tests pass. Normalized tokens and native preprocessing match; parsed target audit confirms all seven intended callees were inlined.

[Evidence and provenance](ftp-passive-port-results.json) retain raw reports and frozen inputs. The [candidate and replay patch](ftp-passive-port-proof.patch) is profile-specific and is not applied. Original shared helper contracts remain intact; the standard runner does not yet support the temporary annotation-omission view required by this weak field-level contract.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_ftp_passive_port.py --run proof/frama-c/codebase/out-ftp-fixed-replies-second --scope general --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_ftp_passive_port_context.py --run proof/frama-c/codebase/out-ftp-fixed-replies-second --proof-run FRESH_PROOF --out FRESH_CONTEXTS
python3 proof/frama-c/codebase/verify_ftp_passive_port_native.py --run proof/frama-c/codebase/out-ftp-fixed-replies-second --out FRESH_NATIVE
~~~
