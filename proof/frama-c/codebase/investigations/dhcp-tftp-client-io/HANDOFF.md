# TFTP client WriteFile / ReadFile — qualified investigation

Worker self-reviewed only; **reviewed=false, accepted=false, certified=false**. Original proof bodies preserved; separate tested repair proposal included.

## Independent final results

- `tftpClientWriteFile`: incomplete (exit -9, timeout=True); no successful nonempty schedule. Raw selection, exact four-field identities, unresolved formulas and warnings are retained in the validation output.
- `tftpClientReadFile`: incomplete (exit -9, timeout=True); no successful nonempty schedule. Raw selection, exact four-field identities, unresolved formulas and warnings are retained in the validation output.

## Scope and source ordering

Write rejects NULL context and NULL nonempty payload before touching `written`. Zero length permits an unused NULL payload and unread/readonly context storage, with optional count zeroing. Active writes may copy into the outgoing packet, ignore the send return, enter DATA, and then use real ProcessEvents errors. Flags are unused.

Read rejects NULL data even at size zero, and resets `*received` before any state dispatch. It uses that same live pointer in the loop. Copying precedes the position update and then the count update. ACK return errors are ignored, block advances, and packet length selects COMPLETE versus ACK. Counter and metadata aliases are retained in the candidate domain and finite tests.

## Initial assessment and one revision

The original baseline has two fixed15s independent wall timeouts. Initial 12 entry contexts completed Eva/From; three Unknown dependency rows occurred in the zero-length Write/Read behaviors. The conservative dependency relaxation adds indirect entry-guard parameters to those dependency clauses, consistently including the no-count Write zero result. It weakens the allowed-dependency claim without changing requirements, frame locations, scalar-value postconditions, helper interfaces or executable bodies. The old constant-zero behavior is not thereby proved semantically false. Initial reports remain immutable. The final snapshot receives fresh Eva→WP and fresh independent WP for both selected targets. Two representative saved contexts include the actual target body; the other ten final saved-context checks select the entry wrapper only. They are explicitly not additional target-body certificates.

Strict evidence inventory: 41 completed nonempty WP exports, 14 incomplete attempts, 24 completed Eva entries and 0 failed entries; 65 complete/literal-or-qualified raw CSV files and 239804 rows. Individual schedules and denominators remain separate.

## Native evidence and controls

Finite-context From status counts: initial {'Valid': 14, 'Unknown': 3}; final {'Valid': 17}. Raw rows and indirect-dependency warnings are retained. This does not establish general API dependencies.

Both original and candidate views: 1050917 finite checks each, including 131359 write cases and 131359 read cases. Source-exact target/helper bodies, actual no-RTOS clock and locks, real NULL/UNUSED socket behavior; no successful backend replacement. There are two excluded readonly-count controls, six admitted unsafe-domain controls, and three deliberately false oracles, all candidate-only. First source sites, library boundaries, reported widths/regions and raw logs remain separate from stack presence.

The actual Read counter alias can report four while copying two bytes; the Write final counter alias can replace its updated metadata with the count. Whole-object comparisons use initialized representations. Sparse/readonly zero contexts are separate. No internal ordinary IO caller exists in the source census, so there is no invented public-caller coverage.

## Confirmed capacity repair proposal

A separate declared `size_t` destination/count witness supplies exactly eight writable bytes and a valid disjoint sixteen-byte packet source. The first eight `0xff` bytes overwrite the live count; adding eight wraps it to seven, then the original function writes a ninth byte. Actual ASan WRITE1 is bound to the target memcpy call and count stack object `[32,40)`, fault offset40. No helper, callback or network path is reached before the fault. The private local-counter patch passes the same witness, 36 size/pattern cases and 1,050,917 regression checks; the sole existing matrix oracle delta is `received=&inDataPos` reporting/advancing2 instead of4 after copying2. Exact original/repaired preprocessing, source hashes and all three capture closures are audited separately. The patch and pending OpenFile patch commute against the captured base, which is applicability evidence only. See `fixes/tftp-read-file-counter-alias`. Shared integration, interface publication and repaired-body formal revalidation remain pending.

The entire proof sequence above uses the original body. Its source-bound diagnostics are not transferred to the repaired native candidate. Payload/count aliases necessarily overwrite final payload bytes with count; arbitrary context/source aliases and callback lifetime are not made safe by this narrow repair.

## Remaining limitations

- The first archive audit failed before any patch/policy/feature command because it compared append-only controller journals to their older recorded prefixes as if immutable source files. Its failure and outputs are preserved. The corrected audit validates exact old prefix hashes against completed plans/statuses, requires every actual source/model/config hash unchanged, and runs the first31+15tests. No proof/native/validator rerun occurred.
- The large native IO matrix enumerates bounded position/length pairs with fixed fill patterns. It checks destination extents, counts, metadata and byte frames; it does not discriminate every wrong source index within a uniform packet, arbitrary payload values, multi-packet network loops or callbacks. The separate repair alias matrix covers four patterns and nine sizes.
- Seven retained unchanged helper interfaces and the effective memcpy contract received a supplemental canonical/model lookup during assessment, after initial generation. Their exact parsed source interfaces were consumed, but this late lookup does not retroactively meet the before-generation canonical lookup ideal or establish provider closure.
- The initial tool-lineage backends entry was an intermediate copy hash before the generator appended abort-only udpReceiveDatagram. A supplemental exact diff/hash record supersedes that metadata; all actual source/setup/native captures used the final bytes. No fake successful backend was introduced.
- Both selected functions remain unreviewed, unaccepted and uncertified. Candidate publication, parsing, body identity, finite native matching and closed captures are not proofs.
- Broad active target candidates are incomplete: their minimal entry requirements admit unsafe memcpy buffers/overlap and invalid sockets. Native faults in those domains are admitted holes, not successful rejection of preconditions.
- Only parameter-error and zero-length behaviors have finite specified frames/posts and conditional termination. No complete active memory, frame, copy, termination, transport, alias or callback theorem is claimed. No loop invariants or fairness assumptions were invented.
- Read uses a live received pointer: received=&inDataPos can advance the shared field twice, and received=&inDataLen resets length before dispatch. Write can overwrite outDataLen by its final written store. No unconditional received<=size or old-metadata-plus-length theorem applies.
- Confirmed separate source defect: initially valid data==received size_t storage permits the original loop counter to wrap and a ninth-byte destination overflow. Local-counter repair is separately native tested and delivered privately; all formal attempts here still concern the original source. Arbitrary alias/callback/backend safety and repaired-body formal closure remain open.
- Actual send errors are ignored at the recorded send/ACK call sites. Finite NULL/UNUSED observations do not by themselves establish a production defect or external reachability.
- SocketReceiveFrom clears optional count before the NULL check. Its independent Typed behavior-only attempt can fail on an infinite-range model translation before producing JSON. No native NULL branch observation or modular caller result supplies independent helper closure.
- Other actual helper bodies and exact candidate interfaces are present, but default/active backend, memory, union, flexible-array and initialization gaps remain. Abort-only native backends do not return success. Missing bodies/specifications remain explicit formal boundaries.
- Behavior-filtered socket schedules cover only their exported obligations; default RTE/global termination cannot be inferred. Dead/pruned paths are not caller coverage. Failed/empty/timeout exports remain diagnostics.
- No ordinary internal production caller of WriteFile/ReadFile was found; named proof functions are finite entry fixtures. Flush remains a selected source body sharing helpers, not an IO caller.
- Measured trace-disabled/no-RTOS LP64 profile only. No silent extension to logging-enabled or RTOS paths. Full runtime/751-share/32376-SDK capture begins at separate setup. The original fixed15s automatic baseline has no SDK/full runtime fingerprint and remains diagnostic.
- The IO proof-profile native matrix executed original/candidate initial annotation views; repaired-body native tests are a separate code-finding record. Exact preprocessing and unchanged native fixtures justify identifying the executable snapshot across the dependency-only revision; no proof or arbitrary-input theorem is transferred.
- Readonly-count and uninitialized-state modular controls retain their exact individual requirement verdicts; timeout/Unknown is not a proved invalidity theorem. Actual mprotect write faults are separate evidence and cannot repair a misleading modular Valid requirement.
- Lane-local templates are reusable candidates, not project-wide canonical adoption; coordinator owns integration and affected-consumer invalidation. Existing main fixes and historical proofs remain separately source-bound.

## Integrity, replay and integration

Initial/final setup each checks 58 commands, 40 actual-body comparisons and 13 matching C/H/importer interfaces. Complete per-phase before/after inputs, models, SDK and runtime manifests, actual argv, lossless seven-column multiline CSV, importer consumption and first-fault controls are archived. 55 prior manifests / 130463 files remain unchanged; first 31 policy and 15 feature tests pass.

Reusable runner package: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-io`. Contracts: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/contracts/packages/tftp-client-io`. Evidence: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-io`. Replay instructions are in `README.md`; the validator accepts explicit fresh baseline, phase/assets/output paths and allows genuine solver-result variance. Outputs are outside specs.

Final validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-io/validation-01`. Annotation-only patch: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-io/assets-final-01/candidate.patch` (SHA256 `f56ec8fa685a8c0d0f6a73eda3691719bae76aac929de9a79491c70b72d4bbc7`). Shared canonical publication and acceptance remain coordinator-owned. The OpenFile send-error repair is a separate pending proposal, not applied by this investigation.
