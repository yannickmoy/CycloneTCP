# DHCPv6 Tick / ProcessMessage — unreviewed investigation

Both targets remain unaccepted. Source-bound modular results, helper body obligations, actual caller contexts and finite native observations are separate. No previous helper certificate was transferred.

Fixed recorded attempts: 40/55 successful nonempty WP exports; 22/22 completed Eva invocations; 209 actual commands. Completed Eva does not mean alarm-free or non-pruned. First 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientTick-original`: 2/5.
- `proof-01/dhcpv6ClientProcessMessage-original`: 13/24.
- `proof-01/dhcpv6ClientTick-scoped`: 73/84.
- `proof-01/dhcpv6ClientProcessMessage-scoped`: 40/57.
- `refined-proof-01/dhcpv6ClientTick-scoped`: 84/84.
- `refined-proof-01/dhcpv6ClientProcessMessage-scoped`: 40/57.

## Contract scope and refinement

Tick permits NULL with no access. NonNULL requires only initialized readable state; an invalid state additionally requires that field writable. The invalid branch proposes a state-only frame/reset to INIT. All eleven ordinary state values remain admitted, without invented interface/netContext initialization or successful handler contracts. Their actual helper/callback/storage obligations are still open, and native admitted-domain controls demonstrate that this broad candidate is not a safe general API contract.

ProcessMessage requires reached descriptor count/length metadata and the actual reached message-type byte. It preserves empty/short/past-end offsets and unused interface/pseudo-header/UDP/ancillary/param fields; it does not demand all payload bytes initialized. The inherited GetLength/At contracts are stronger than the body-directed candidate, including At’s unconditional offset+length restriction. The empty-buffer/nonzero-offset actual return remains a legitimate source path even though Eva reports that inherited precondition invalid. Unsupported logical prefix-sum evaluation, returned-pointer initialization and packed/array-model obligations remain unresolved. Matched ADVERTISE/REPLY forwarding has incomplete parser/context/lifetime requirements and is explicitly not closed.

The initial global exits predicates accidentally referred to live state/buffer fields after unrestricted callee effects. One expression-only refinement selects those exit promises at entry. It adds no requirement, frame, termination assumption, helper postcondition or clock/callback preservation premise. Initial clauses and all failed attempts remain preserved. A full valid modular Tick export still would not validate its invoked handlers or eliminate the admitted native failures.

Actual FSM/parser, buffer, IPv6/NIC, endian, clock and noRTOS lock bodies are retained where selected. Remaining send/random declarations use inherited unresolved contracts in formal runs; their generated specifications and invalid destinations are diagnostics. Native send/random/multicast boundaries abort, never succeed. No primitive or security claim is made.

## Caller and model limits

The formal fixture named proofTickFuture has no stable-clock premise: the real volatile clock allows the due branch, reaching missing-spec random/send declarations. It is not a quiet-state theorem. Actual netTick is retained as a formal ordinary caller, but NDP/TCP/DNS defaults, invalid effects and later callback propagation prevent scheduler closure. It has no native whole-scheduler claim. All actual function-pointer, alias/lifetime, union/Typed, skipped alignment and local-libc assumptions stay attached to the raw logs.

Message fixtures allocate real flexible-array descriptor storage with checked allocation; allocation failure can bypass the reached packet path and is not treated as successful allocation. No bare-NetBuffer chunk[0] fixture is used in this batch. Native packet/descriptor frames and all eleven state-entry counters are finite observations, not proofs for arbitrary heaps or callbacks.

## Native observations

- `native-01`: {"original": {"checks": 101799, "ticks": 330, "messages": 51468, "callbacks": 6, "states": [7, 6, 7, 6, 6, 7, 7, 7, 6, 7, 7]}, "scoped": {"checks": 101799, "ticks": 330, "messages": 51468, "callbacks": 6, "states": [7, 6, 7, 6, 6, 7, 7, 7, 6, 7, 7]}}.
- `refined-native-01`: {"original": {"checks": 101799, "ticks": 330, "messages": 51468, "callbacks": 6, "states": [7, 6, 7, 6, 6, 7, 7, 7, 6, 7, 7]}, "scoped": {"checks": 101799, "ticks": 330, "messages": 51468, "callbacks": 6, "states": [7, 6, 7, 6, 6, 7, 7, 7, 6, 7, 7]}}.

Both-view positive cases cover the recorded NULL/invalid/stopped/quiet/transition states, fixed actual volatile samples, callback mutation, short/empty/past-end/one- and two-chunk messages, sparse type storage and readonly unknown packets. The readonly context is the stopped INIT fixture. Initial RELEASE cases start with running FALSE and do not discriminate a clearing write; the separate refined native fixture starts running TRUE for RELEASE future and exhausted-due cases, distinguishing preservation from clearing without changing production bodies or case counts. Sending and random generation are outside the returning native scope. The send control observes only the named abort boundary.

Candidate-only controls are classified individually: excluded storage/writability, admitted candidate-domain holes, one deliberately false frame oracle, and the abort-only send boundary. Actual first fault/frame/source hash, read width, allocation geometry and source predictions remain separate; a prediction mismatch stays nonpositive and is not repaired by rerunning. Freeing the context in a callback demonstrates a missing lifetime restriction in the candidate, not an external-reachability or blanket production-fix claim.

## Provenance and findings

{
  "new_production_defect_confirmed": false,
  "specification_findings": [
    "Initial candidate live-exit guard constrained mutated fields; corrected by the executed entry-label refinement, with initial evidence retained.",
    "Inherited netBufferAt domain excludes a source-safe empty/past-end path; no production fix or helper contract repair in this task."
  ],
  "candidate_domain_controls": "Unconstrained ordinary handler/parser/context lifetime requirements admit native failures. These are candidate-domain holes, not evidence that legitimate public callers violate their complete lifetime contracts.",
  "known_private_parser_repairs": [
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/fixes/dhcpv6-ia-na-cursor/implementation.patch",
      "sha256": "b01a2d89cfac94cd02e40c172abe74cf91fd082a283b90cc9f3010ee8cc7c9c1",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    },
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply-cursor-fix/fixes/dhcpv6-client-option-cursors/implementation.patch",
      "sha256": "0a7216bc2d6d13f9d74ff26edd6b15a894fc281cc21101cb58de1c8c11358310",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    }
  ],
  "source_binding": "All current evidence is tied to captured unrepaired parser source93cbd79f...; prior private cursor variants are not silently substituted.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

{
  "message_ordinary_caller": "The actual UDP callback registration source is audited, but the UDP receive/registry dispatcher body is not executed or proved here. Direct Message fixtures are not general public UDP caller coverage.",
  "initial_exit_guard": {
    "source": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-tick-message/proof-01/dhcpv6ClientTick-scoped-obligations/typed/dhcpv6ClientTick_exits_part01_Why3_Alt_Ergo_2_4_3.ae",
    "sha256": "36381180b971d8f6cdc44be06f37f4163b7771f1288f8486a9178d8d71e62e27",
    "exact_goal_tail": "goal wp_goal :\n  (forall t:(int,int) farray. forall t1:(addr,int) farray.\n  forall t2:(addr,int) farray. forall a:addr. (let a1 = shift(a, 11)\n  : addr in (let x = (t1[a1]) : int in ((not (null = a)) ->\n  (((t2[a1]) = 0) -> ((region((a).base) <= 0) -> (is_uint32_chunk(t2) ->\n  (is_uint32_chunk(t1) -> (linked(t) -> (is_uint32(x) -> (valid_rd(t, a1,\n  1) -> ((0 <= x) and (x <= 10)))))))))))))\n",
    "diagnosis": "Entry state is0 in t2; the exit-state value x in t1 is otherwise only uint32. The conclusion requires x in0..10. The initial candidate thus imposes an unintended condition on live exit-state after handler effects, not merely an unproved entry-state test.",
    "proposed_change": "Label entire conditional exits guard with old/Pre. Preserve all requirements, normal-return behaviors, termination clauses, helper bodies/contracts and statement annotations.",
    "status": "Unexecuted refinement proposal until fixed initial proof/native captures close."
  },
  "volatile_future_fixture": "No stable clock premise. proofTickFuture Eva reaches due branch and default netGenerateRand/SendMessage/range specifications; invalid assigns destinations remain nonpositive. Finite native clock vectors do not transfer.",
  "scheduler": "Actual netTick formal caller reaches NDP/TCP/DNS defaults, invalid effects and callback pointer propagation. Native scheduler not executed.",
  "buffer": "netBufferLengthSum unsupported in Eva; zero-chunk/nonzero-offset hits inherited At overflow precondition despite actual safe NULL return. Model/call-cut gap retained; no offset restriction added.",
  "callbacks": "Arbitrary mutation/free/reentrancy and later netContext rereads remain open. The native timeout callback frees the context, and the actual later READ8 is an admitted candidate-domain hole; this is not a callback-free path or external-reachability theorem.",
  "allocation": "Actual flexible NetBuffer storage uses checked real allocation. Formal NULL allocation branch can bypass packet path; no malloc-success bridge.",
  "model": "Typed only; all emitted union, skipped alignment/function-pointer, declaration-merge and local libc assumptions retained. Empty/missing/error/timeout reports are nonpositive.",
  "baseline": "Fresh15s diagnostic baseline captures source/config/tool/full shares but has no SDK fingerprint. Every separate setup/identity/proof/native phase is contemporaneously wrapped with751shares/32376SDK. Historical wrapper schema flag does not negate these captures.",
  "draft_failure": {
    "scope": "Unexecuted reporting draft syntax rejection",
    "reason": "dict comprehension closed with bracket",
    "analysis_native_inputs_changed": false,
    "reader_invoked": false
  },
  "annotation_counts_per_candidate_instance": {
    "Tick": {
      "requires": 2,
      "terminates": 1,
      "exits": 1,
      "behaviors": 2,
      "assigns": 2,
      "ensures": 1,
      "from": 1
    },
    "Message": {
      "requires": 4,
      "terminates": 1,
      "exits": 1,
      "behaviors": 2,
      "assigns": 2,
      "ensures": 0,
      "from": 0
    }
  },
  "annotation_duplication": "Two target contracts each matched in C/H/private/formal/native; false-target adds false_effect. No helper or statement annotation changed; refinement changes only exit labels.",
  "reviewed": false,
  "accepted": false,
  "certified": false,
  "initial_diagnosis_chronology": "The nested initial_exit_guard status is preserved verbatim from the pre-refinement diagnosis. The refinement was subsequently executed once in refined-setup-01, refined-identity-01, refined-proof-01 and refined-native-01; those closed captures and counts are reported separately."
}

The original diagnostic baseline has no SDK fingerprint. Every separate parse/identity/proof/native phase is enclosed by full 751-share and 32,376 SDK/toolchain captures. This is not a whole-host or Python-module freeze. Matched target C/H/private clauses, inherited mismatches, actual commands, successful goal identities and full multiline CSVs are retained. Earlier private parser cursor repairs remain separate source versions and were not silently installed into this snapshot.

Portable replay/read-only validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-tick-message/REPLAY.md`. All published flags remain false; coordinator integration and acceptance are separate.
