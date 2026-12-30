# DHCPv6 Init / Solicit — unreviewed investigation

Both targets remain unaccepted. Independent target schedules, helper body checks, modular/combined caller evidence and finite native observations are separate. No previous helper certificate is transferred.

Fixed recorded attempts: 47/50 successful nonempty WP exports; 16/16 completed Eva invocations; 247 actual commands. Completed Eva does not mean alarm-free or non-pruned. First 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientStateInit-original`: 4/22.
- `proof-01/dhcpv6ClientStateSolicit-original`: 23/62.
- `proof-01/dhcpv6ClientStateInit-scoped`: 55/79.
- `proof-01/dhcpv6ClientStateSolicit-scoped`: no successful exported schedule.
- `refined-proof-01/dhcpv6ClientStateInit-scoped`: 70/80.

## Contract and source scope

The initial Init candidate reads interface/running unconditionally, then guards link and link-local storage by reached accesses. Stopped, link-down and nonpreferred behaviors propose no-write early returns. The preferred branch remains admitted with unresolved Flush, range, context writes and state/callback obligations. Native readonly-context failure is an admitted candidate-domain hole, not a rejected-precondition success.

The initial Solicit candidate requires only initialized readable timestamp/timeout, which are always accessed after the actual clock call. It does not silently constrain count, state, callbacks, interface or netContext on legitimate future paths. Due/send/write/callback branches remain admitted and insufficiently specified. There is no full-body frame, termination or functional-output closure. Unsafe admitted controls are kept separate from excluded storage controls.

Actual unsigned arithmetic is preserved. The deadline wraps timestamp+timeout; retransmission range arguments compute wrapped doubling and tenth adjustments before the later cap. First range is inclusive of the nominal timeout, despite the source comment saying strictly greater. No strict endpoint, unbounded-time equivalence or stable clock equality is inferred. Functional range wrapper analysis does not inspect a primitive or make any security claim.

Init caches interface before running/link checks. Solicit uses a cached first sample for some later writes, ignores SendMessage return, and rereads mutable context fields. Actual ChangeState and CheckTimeout sample the volatile clock again. Callback changes to state, interface, netContext and clock can affect later accesses; no preservation or initialization bridge is assumed.

## Helper and caller qualifications

The selected real source bodies and exact separate formal SendMessage are retained. The inherited link-local getter contract is stronger than the target field domain and lacks an exact return postcondition; a completed proof of that inherited contract does not establish the needed caller return fact. Existing declaration/definition/private merges, Typed union warnings, skipped checks, libc/memory and allocator-array limitations remain attached to raw reports. The functional range wrapper is checked only relative to the opaque existing primitive interface.

Actual dhcpv6ClientTick and fixture callers are investigated. The extracted netTick artifact is unused in this schedule; there is no whole scheduler or receive/network closure. The formal future fixture has no equality premise for a real volatile sample: due-dependent paths and invalid/uninitialized effects must stay visible. Dead/pruned/Extern properties are not caller coverage.

The separate SendMessage body supplies no accepted backend certificate. Native send, primitive random generation and multicast boundaries abort; they never fabricate successful return values. Full send/error/OOM/callback paths remain outside returning native evidence.

## Finite native observations

- `native-01`: {"original": {"checks": 270, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [26, 81, 0, 0, 0, 0, 0, 0, 0, 0, 0]}, "scoped": {"checks": 270, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [26, 81, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}.
- `refined-native-01`: {"original": {"checks": 270, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [26, 81, 0, 0, 0, 0, 0, 0, 0, 0, 0]}, "scoped": {"checks": 270, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [26, 81, 0, 0, 0, 0, 0, 0, 0, 0, 0]}}.

Positive original/scoped runs cover finite stopped/link-down/not-preferred Init, future and due preference-choice Solicit, ordinary Tick dispatch, readonly storage, unused-field byte patterns and degenerate NULL-context range calls. Formal callers retain partially uninitialized objects; ASan/UBSan native checks are not a general uninitialized-memory detector. The actual state and timeout callbacks change context fields and systemTicks; entry observers record the real unlock/relock pointers. These are finite fixtures, not arbitrary-callback preservation or general clock theorems.

Candidate-only controls distinguish excluded storage, admitted readonly/lifetime holes, deliberately false functional oracles and named abort boundaries. Raw first diagnostic/frame, source hash/literal, width and allocation geometry are authoritative; a stack call site is not silently treated as a first fault. Predictions and actual observations are compared separately; an unexpected mismatch is nonpositive and preserved.

## One annotation refinement

The refinement keeps all four Init entry requirements and the Solicit candidate unchanged. It adds an explicit unrestricted preferred behavior and complete/disjoint Init partition; no additional call is excluded. The real link-local getter receives a guarded state-field/NULL-result contract with independently checked return/frame/termination obligations. Public ipv6.h remains unannotated because it is parsed before the complete NetInterface type; only the definition/private prototype is synchronized. No full public C/H match, callback preservation, initialization or clock equality is inferred. New valid NULL/partially initialized getter callers and missing-state/false-result controls are separate from initial evidence. Unchanged Solicit independent proof is not retried.

## Provenance and preparation history

Initial setup had seven Frama parse failures and two strict formal-Send syntax failures because the extraction omitted its original TU-local option list. Fresh primary-fixed adds only the exact original initializer to three Send units. Original mapped sources, commands and failures remain. Corrected setup and identity checks do not retroactively repair that history.

The original diagnostic baseline has no SDK fingerprint. Every separate setup/identity/proof/native phase is enclosed by full 751-share and 32,376 SDK/toolchain captures. The wrapper historical field no_retroactive_primary_or_parse_capture remains unchanged; it does not negate this batch’s actual captures from its first separate setup. This is not a whole-host or Python-module freeze. Target C/H/private clauses, inherited mismatches, ordered actual argv, exact successful goal identities and full multiline seven-column CSVs remain preserved.

Source/finding reconciliation:
{
  "new_production_defect_confirmed": false,
  "specification_findings": [
    "Initial getter lacks exact return information and demands whole-interface readability; one source-exact guarded definition/private contract refinement investigated without narrowing target entry domains.",
    "Init complete/disjoint partition still leaves modular caller assertions/frame obligations open; no unconditional frame or initialization bridge is introduced."
  ],
  "candidate_domain_controls": "Readonly preferred Init, readonly due Solicit, and context lifetime ending inside timeout callback satisfy broad initial target entry requirements but fail actual body checks. These are candidate-domain holes, not evidence that legitimate public callers violate their complete lifetime contracts.",
  "source_arithmetic": "First functional range includes its nominal lower endpoint despite a strictly-greater source comment. No protocol defect or remote reachability is established; no primitive execution or successful endpoint provider is fabricated.",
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
  "source_binding": "All current views use captured snapshot bodies; prior private cursor variants are not silently substituted. Parser bodies are selected formal context but have no returning native Message/parser execution in this batch.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Final qualifications:
{
  "refinements": 1,
  "target_domain_narrowed": false,
  "public_getter_header": "Unchanged and unannotated, parsed before complete NetInterface; exact definition/private contract matching only.",
  "model": "Typed union-unsoundness and skipped alignment/function-pointer checks retained per schedule. Getter complete count is model-qualified, not an accepted provider certificate.",
  "clock": "Actual volatile samples remain unconstrained; finite native clock settings/callback mutations are observations, not equality or initialization premises.",
  "caller": "Initial/refined modular Init caller assertions and one frame obligation remain open despite quiet behaviors and complete/disjoint partition. Combined WP can contain only residual termination/exits after Eva; never interpret that as fresh independent RTE/body closure. Full literal CSV retains the actual Eva/From/Dead/Extern statuses.",
  "native": "Both-view positive cases and candidate-only 15 controls are separate. Actual unchanged source bodies, entry observers only, named abort-only primitive/send/multicast boundaries. Actual normal send/OOM/error paths and arbitrary callbacks remain outside returning native scope. Unused native fields carry byte patterns; ASan/UBSan are not general uninitialized-memory detectors.",
  "symbols": {
    "status": "Reporting-only correction before any final validator invocation; no analyzer/native rerun.",
    "old_draft": "validate_replay-v2.py",
    "old_sha256": "14300282996ef5509be4f71903b54241300df200736d6a525f012ed11c7d2211",
    "new_sha256": "073057e243595337c2b8d43813f68a80493798d864fa7ad884117dec6e41245e",
    "observation": "Real nm lacks standalone netLock/netUnlock after optimization and uncalled Message/parser/buffer symbols after section GC. Do not retain obsolete Tick/Message predecessor symbol requirements.",
    "positive_binding": "Cross-TU actual target/functional-range/getter and entry-observer symbols; native callbacks2 and lock/unlock2 with exact six-event pointer trace; source/preprocess identity strips only declared entry observer calls. Source bodies unchanged, no fictitious lock backend.",
    "reviewed": false,
    "accepted": false,
    "certified": false
  },
  "preparation": "Initial 29 setup commands retain seven Frama parse failures and two Send strict syntax failures from omitted TU-local static option-list initializer; corrected views add only that exact original global. No production executable change, diagnostic overwrite, limit increase or same-schedule substantive retry.",
  "captures": "Automatic baseline SDK fingerprint empty; every separate setup/identity/proof/native phase captured 751 installed share and 32,376 SDK/toolchain files. Historical no_retroactive_primary_or_parse_capture schema field does not negate these current actual captures. Not a whole-host or Python-module freeze.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Portable replay/read-only validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-init-solicit/REPLAY.md`. All published flags remain false; coordinator integration and acceptance are separate.
