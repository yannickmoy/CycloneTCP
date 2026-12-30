# Repaired-snapshot DHCP NAK investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | incomplete: exit -9, timeout True |
| proof-01/logical-helper | 38/48 |
| proof-01/reset-helper | 89/89 |
| proof-01/getter-helper | 149/151 |
| proof-01/endian-helpers | 4/4 |
| proof-01/state-helper | 41/53 |
| proof-01/clock-helper | 2/2 |
| proof-01/lock-helpers | 12/12 |
| proof-01/length-helper | 24/24 |
| proof-01/at-helper | 43/59 |
| proof-01/modular-callers | incomplete: exit 1, timeout False |
| proof-01/ordinary-dispatcher | 25/59 |
| proof-01/false-target | 0/19 |
| proof-01/missing-requirements | incomplete: exit 1, timeout False |
| fixture-proof-01/combined-proofNakMismatch | incomplete: exit -9, timeout True |
| fixture-proof-01/combined-proofNakInitialized | incomplete: exit 1, timeout False |
| fixture-proof-01/combined-proofNakReadonly | 276/285 |
| fixture-proof-01/combined-proofNakParent | incomplete: exit 1, timeout False |
| fixture-proof-01/combined-proofNakMacMismatch | incomplete: exit 1, timeout False |
| fixture-proof-01/combined-proofNakMissing | incomplete: exit 1, timeout False |
| fixture-proof-01/combined-proofNakDispatch | 193/201 |

## Native observations

- native-01/original: checks=8105 direct_calls=870 dispatch_calls=336 parse_callbacks=256 state_callbacks=128 registry_calls=1 packet_frees=1.
- native-01/view: checks=8105 direct_calls=870 dispatch_calls=336 parse_callbacks=256 state_callbacks=128 registry_calls=1 packet_frees=1.

## Scope and limitations

This is a fresh repaired-snapshot investigation of dhcpClientParseNak, not a transfer of the earlier ACK companion observations or historical NAK proof. The actual NAK body is unchanged relative to the audited historical body, but the current repaired getter and current helper/profile inputs are captured and replayed independently. Reviewed, accepted and certified remain false.

The initial guarded entry contract requires only the reached context/interface/NIC-chain, transaction and message-xid reads. The logical NIC call happens before xid rejection. Under the measured VLAN profile it reads interface->netContext and the bounded MAC/parent chain; a mismatching transaction does not make the interface unused. Conversely, ipAddrIndex, state, callbacks, DNS mode, client lock pointer and packet option storage are not read on that mismatch path and are not globally required. Length zero does not prevent the unconditional xid read. No global running flag, full-object initialization, arbitrary index bound or output writability is added merely to satisfy a downstream helper.

The candidate claims no writes and conditional termination only for transaction mismatch; those clauses are not a completed independent proof. The xid-matching forward domain remains an unfinished diagnostic candidate: MAC/options/state/callback/reset storage, initialization, writability and lifetime conditions are incomplete. It admits unsafe readonly output and callback-invalidated pointer cases. Such cases are admitted candidate-domain holes, not successful excluded-precondition controls and not a validated full API theorem. The source callback contract and ordinary network ownership/reachability require separate review; finite failures are not asserted remotely reachable defects.

Source order is preserved: actual NIC lookup, xid/MAC checks, actual getter and four-byte server-id guard, state-dependent server comparison, parse callback, immediate callback-error return, actual ResetConfig, then ChangeState. REQUESTING/RENEWING compare the server address; REBOOTING/REBINDING skip that comparison; other states return. Successful parse callbacks can change context.interface, index, state and DNS mode before ResetConfig rereads them. The initially cached interface supplies the early logical lookup and, after the callback, only the profile-dependent mDNS path, which is disabled here. No post-callback preservation of cached or reread fields is assumed. The target performs no further packet read after its parse callback in this measured profile; the completed direct packet-free callback observation is finite and does not establish a general ownership/lifetime API.

The target C/H/private contracts are matched and explicit quote-search paths select the intended view from the first setup. The effective parsed NAK termination predicate is the intended transaction-mismatch condition, not the older public-first false predicate seen in the ACK investigation. NIC remains C/private matched against its current thin public declaration; that mismatch and any merge warnings are retained. The logical compared_zero and next_reached assertions remain checked obligations and possible cuts, not successful helper guarantees. The actual MAC_UNSPECIFIED_ADDR definition is supplied from core/ethernet.c. No initialization bridge is added.

ResetConfig uses its exact existing C/H/private contract and actual body; ChangeState and no-RTOS helpers use source-matched scoped annotations and actual bodies. Reset writes four address fields before rereading manualDnsConfig. Its alias/frame and initialization obligations remain separate from finite disjoint-object observations. ChangeState samples the actual volatile clock, writes timestamp/timeout/count/state, then may unlock, call stateChangeEvent using reread context fields, and relock using the reread client netContext. No clock equality, callback termination, callback frame or lifetime premise is invented. The setup audit verifies there is no residual statement contract replacing the volatile read.

The repaired getter is independently selected with its current conservative whole-option initialization and length cap, while its Typed pointer/initialization and caller requirements remain open. No completed diagnostic is silently accepted as a provider. The local string/memset/memcmp model, packed objects, Typed union/separation warnings, skipped function-pointer checks and all raw model diagnostics remain limitations. Byte-model results and installed-model edits are not used.

Finite fixture contexts and ordinary dispatcher evidence remain separate from the independent target. Library-entry Eva initialization can expand the readonly fixture's static NetContext graph before reaching the target. Every original timeout and missing saved state is retained; missing combined contexts are skipped, not called proved. The supplemental program-entry fixture phase used the actual C static/const initializers of those same closed fixture mains and reran only their affected Eva/combined contexts. It does not initialize arbitrary API objects, change target/helper contracts, or transfer finite context facts into an independent proof.

The native fixture uses actual original and annotated source bodies, actual no-RTOS lock/clock functions, concrete callbacks, the ordinary ProcessMessage body and a real UDP callback registration/invocation/unregistration. There are no successful backend replacements. It checks full context/interface/network/packet/buffer byte frames in its matrix, discriminating nonzero initial address/mask/gateway values and both DNS modes. Callback errors retain their own prior mutations. Direct-call, dispatcher and registry counters have distinct meanings; on_parse callback counts exclude the separately counted free_packet callback. State callback fixtures also check post-callback lock-pointer mutation. This profile has one IPv4 address slot and two DNS slots; the valid index assignment remains zero, so the positive matrix cannot discriminate a change between valid indices. The separate UINT_MAX control observes an invalid-index reread only if its actual first fault matches. The generic earlier proposal does not establish a two-valid-index case. DHCP_TRACE_LEVEL is undefined and evaluates to zero in the actual conditional-compilation guards; no enabled logging-provider theorem is claimed. Both actual positive outputs match the pinned pre-execution counter decomposition; predictions alone would not have been observations.

The completed direct packet-free fixture observed only the concrete callback and subsequent live reset/state objects. It does not execute a freed packet through the ordinary dispatcher or prove arbitrary callbacks safe. Readonly and sparse early inputs remain separate from the fully initialized byte-frame fixtures. Native ASan/UBSan observations do not establish C effective-type/provenance, arbitrary uninitialized-read safety, concurrent volatile behavior, general alias safety or whole-network reachability. Protocol byte-buffer/flexible-member fixtures retain the measured GNU C/packed ABI limitation.

Runtime controls execute on the candidate build only; positive observations use both original and candidate builds. Four runtime controls target excluded entry storage. Readonly-forward, callback-clears-interface, callback-bad-index and state-clears-lock target admitted unfinished forward domains. The abort sentinel is explicitly nonreturning and is not a memory-safety rejection. First-fault attribution must match the actual source function, literal line and file hash; reported width/region/index are retained when present and never inferred from stack-symbol presence. A trailing fixture assert alone does not establish the intended failure. Named false-post and missing-requirement reports remain nonpositive when missing, interrupted, translated unsuccessfully or ineffective; native outcomes cannot repair formal controls.

Both full-Wall target syntax diagnostics retain the existing unused-parameter errors. The distinct executable build profile keeps format, ABI/type and implicit-declaration errors strict without suppression flags; all consumed native units and SDK headers are captured. The diagnostic baseline has no SDK fingerprint. Every separate setup/proof/native phase starts with a full source/header/generated-config/tool and 751-share/32,376-SDK capture, with exact commands and after equality. Full captures do not mean every host library or Python module was frozen. Nonzero/timeout/empty JSON remains diagnostic; only successful nonempty unique two-/four-field goal schedules count. Full seven-column CSV continuations and duplicates, entry preconditions, body/callee checks and finite From results remain distinct.

No production implementation, model, global configuration or shared registry was modified. Earlier seals remain immutable. The investigation reports incomplete candidate contracts and helper/model/callback boundaries; it does not assert another confirmed executable repair. Required policy/feature checks run only after substantive captures close.

In the initial broad batch all ten library-entry Eva attempts time out before exporting complete fixture contexts; none supplies a saved-state combined proof. Independent NAK reaches 242 scheduled obligations but times out before a completed export. The modular caller batch aborts during Typed translation with Undefined array-size (uint8[]), retaining union-unsoundness and packed-cast diagnostics. These are separate failure classes, not successful target/caller certificates. Console totals that include automatically classified complete/disjoint behavior categories are kept separate from exported unique goals.

The completed native runs match the pre-execution oracle exactly in both views: 8,105 checks, 870 direct calls, 336 dispatcher calls, 256 on_parse callbacks, 128 state callbacks, one real registry delivery, and one additional direct packet-free callback. The readonly write fault is an ASan SEGV at ResetConfig's first address assignment; ASan identifies a write but provides no byte width or allocation region. The invalid-index callback is diagnosed at that same source assignment with index 4294967295 into Ipv4AddrEntry[1]. Null-member and abort diagnostics remain distinct from width/region-bearing memory reports.

The program-entry supplement changes neither the broad entry contract nor any fixture C body. Its one-parent Eva observation validates compared_zero in that concrete state but leaves next_reached and the quantified call requirements unresolved. Initial independent helper cuts remain independent; a finite Eva assertion status does not discharge those obligations or arbitrary chain cases. Dead callback/reset successors on genuine earlier returns are excluded from later-path coverage.

Combined selections include NAK, the named fixture, and the declared helper set; some helper bodies are not reached in a given early-return fixture. Aggregate combined numerators therefore are not counts of only live NAK obligations, and function-specific exports and raw Dead/unreachable rows must be consulted. The combined runs retain Why3 unbound-variable translation failures for netBufferAt's first_chunk postcondition, as well as independent Typed array-size aborts; no model edit or extra retry is used to suppress them.

## Runtime controls

- native-01/negative-null-context: excluded NAK entry-domain control; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-null-message: excluded NAK entry-domain control; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-null-interface: excluded NAK entry-domain control; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-null-netcontext: excluded NAK entry-domain control; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-readonly-forward: admitted unsafe NAK forwarding domain; not rejected precondition; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-callback-clears-interface: admitted unsafe NAK forwarding domain; not rejected precondition; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-callback-bad-index: admitted unsafe NAK forwarding domain; not rejected precondition; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-state-clears-lock: admitted unsafe NAK forwarding domain; not rejected precondition; first intended memory site matched=True; explicit abort marker=False.
- native-01/negative-parse-abort-sentinel: explicit abort-only callback boundary, no memory/normal-return proof; first intended memory site matched=False; explicit abort marker=True.

## Replay

Generate a fresh matching profile with run_baseline.py --assets --out from CycloneTCP. primary/run_nak.py accepts --run --assets --out and --phase setup/proof/native, with launch.py/full SDK wrapper. Never load a historical saved state into a fresh source run. Fixed120s wall/1s prover/par1 limits remain unchanged. If present, fixture-entry/run_nak.py --phase proof runs only the supplemental program-entry Eva/combined contexts; no repeated independent or native claim.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and a fresh --out. It checks full captures, exact ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, full CSVs and actual source-bound native controls without rerunning analysis or tests; solver variance is allowed.

The first31policy/15feature tests ran after substantive captures. All preceding local seals were rehashed.
