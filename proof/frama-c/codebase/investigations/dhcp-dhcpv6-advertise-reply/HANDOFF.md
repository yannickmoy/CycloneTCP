# DHCPv6 Advertise / Reply — unreviewed investigation

Both direct targets remain unresolved. `reviewed=false`, `accepted=false`, `certified=false`. No prior helper certificate was transferred.

Fresh fixed schedule: 14/31 nonempty successful WP exports, 10/10 completed Eva attempts; 110 actual commands. Failed, timed-out, empty or partial exports remain nonpositive. First policy 31 and feature 15 tests passed.

## Independent source-bound results

- `dhcpv6ClientParseAdvertise-original`: no successful exported schedule. Model, helper and callback qualifications remain attached.
- `dhcpv6ClientParseReply-original`: no successful exported schedule. Model, helper and callback qualifications remain attached.
- `dhcpv6ClientParseAdvertise-scoped`: no successful exported schedule. Model, helper and callback qualifications remain attached.
- `dhcpv6ClientParseReply-scoped`: no successful exported schedule. Model, helper and callback qualifications remain attached.

## Exact scope and open obligations

Advertise caches the interface before its state guard. The candidate permits a non-SOLICIT context with unused message, transaction storage and arbitrary length. A reached transaction comparison requires only the three packet bytes and initialized context transaction ID. Reply always reaches that comparison. Wrong-transaction paths retain arbitrary lengths and unused pointed-interface/netContext storage. No initial state is required for Reply until its actual later state read.

The candidate proposes frame and conditional termination/exit clauses only for these early guards; they are not independently proved here. Matching-transaction forwarding intentionally has incomplete option extent, context output, lifetime and helper requirements: it is not a safe general API contract. In particular, matching short lengths and callback-invalidated packets are admitted candidate-domain holes, not rejected-precondition successes. Actual length subtraction, callback ordering, cached server-ID option/interface pointers and later context/state/netContext rereads remain source-bound obligations.

Actual IA/getter/status/CheckServerId/IPv6/NIC/clock/lock/net-buffer bodies and inherited contracts are retained. Declaration merging, Typed union warnings, skipped alignment/function-pointer checks and local libc-model assumptions remain explicit in raw logs. Independent target/helper, modular caller and saved-Eva combined schedules are distinct. No initialization, stable-clock, callback preservation or successful backend premise was inserted.

The two frozen ordinary-caller fixtures allocate a bare NetBuffer with flexible chunk[] and then access chunk[0] without storage. Their Eva, modular and combined results remain nonpositive, including the unsized-array translation failures. The original planned native fixture has not been executed; its fresh native-only replacement uses checked allocated flexible-array storage. No formal caller result transfers from those later finite native observations.

## Native observations and controls

{
  "original": {
    "observed": {
      "advertise_entries": 534,
      "reply_entries": 552,
      "checks": 2002,
      "parse_callbacks": 29,
      "state_callbacks": 3
    },
    "original_unexecuted_counter_prediction_matches": false,
    "corrected_counter_prediction_matches": true,
    "native_fixture_correction": {
      "status": "Source-derived preparation defect discovered before any native execution; formal phase remains frozen",
      "original_native_sha256": "2bc5314d2a03d0c5288cc4c90416b116ae0c25f8e4fc39621fcf14ed1fab62c9",
      "corrected_native_sha256": "9bd396d07bf0d2e3ff46155617f5c9bbf3b15e1590672068772c681542ca8444",
      "source_header_sha256": "c7348fab6c18ec62ff578974406aae8e78ea495f285e4f1efa1275760dbfdc92",
      "declaration": "NetBuffer.chunk[] is flexible; NetBuffer b alone contains no ChunkDesc.",
      "formal": "proofMessageUnknown/proofMessagePair construct insufficient local storage then write chunk[0]. Preserve all original formal/Eva/combined results nonpositive as invalid fixtures, including observed WP unsized-array translation abort. No formal source correction or rerun.",
      "native": "Original planned native schedule has not run and will not be represented as executed. Fresh native-only copy allocates sizeof(NetBuffer)+sizeof(ChunkDesc), checks allocation, initializes one chunk and frees it after the560-case dispatcher loop. All target/helper C/H, function bodies, contracts, ordinary paths and negative controls are unchanged.",
      "corrected_predictions": {
        "advertise_entries": 534,
        "reply_entries": 552,
        "checks": 2002,
        "parse_callbacks": 29,
        "state_callbacks": 3
      },
      "counter_delta": "One new actual allocation check; old2001 prediction retained in original plan. Counts remain predictions until execution.",
      "refinements": "Routine native fixture/tool correction, not a production or formal-domain refinement.",
      "reviewed": false,
      "accepted": false,
      "certified": false,
      "corrected_assets": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply/primary-native-fixed",
      "formal_and_original_native_inputs_preserved": true
    },
    "prediction_qualification": "Source-derived predictions are retained separately; a difference does not silently rewrite the plan or rerun native. Actual successful assertions and raw counters remain the evidence.",
    "timer_observations": [
      {
        "input_t1": 0,
        "input_t2": 0,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 0,
        "input_t2": 3,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 0,
        "input_t2": 4294967295,
        "stored_t1": 2,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 0,
        "stored_t1": 1,
        "stored_t2": 1,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 3,
        "stored_t1": 1,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 4294967295,
        "stored_t1": 1,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 0,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 3,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 4294967295,
        "stored_t1": 2,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311530,
        "input_t2": 0,
        "stored_t1": 2863311530,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311530,
        "input_t2": 4294967295,
        "stored_t1": 2863311530,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311531,
        "input_t2": 0,
        "stored_t1": 2863311531,
        "stored_t2": 0,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311531,
        "input_t2": 4294967295,
        "stored_t1": 2863311531,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967294,
        "input_t2": 0,
        "stored_t1": 4294967294,
        "stored_t2": 2147483645,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967294,
        "input_t2": 4294967295,
        "stored_t1": 4294967294,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967295,
        "input_t2": 0,
        "stored_t1": 4294967295,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967295,
        "input_t2": 4294967295,
        "stored_t1": 4294967295,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      }
    ],
    "symbols": {
      "dhcpv6ClientParseAdvertise": true,
      "dhcpv6ClientParseReply": true,
      "dhcpv6ClientProcessMessage": true,
      "dhcpv6ClientCheckServerId": true,
      "dhcpv6ClientParseIaNaOption": true,
      "dhcpv6ClientParseIaAddrOption": true,
      "ipv6AddAddr": true,
      "ipv6GetAddrState": true,
      "netBufferGetLength": true,
      "netBufferAt": true,
      "proofObserveAdvertise": true,
      "proofObserveReply": true
    },
    "log_sha256": "2db9fd4ae265587fdc1792a8b8cd2e8d640512ef9d901b93e8c000c376e09bc2",
    "nm_sha256": "e8aaafaa76ebf319f2b33022a11fda714ddf093632848d2f15a53db520d74a23",
    "ldd_sha256": "42fca521d2df8c119f7fdbbc73d07ed2512515eb7f41b0f59d85b392bad96cbc",
    "classification": "Finite actual parser/error/IA/address and ordinary ProcessMessage paths; source-derived wrapped timer observations are not a desired-behavior or protocol guarantee. Sparse/readonly errors, callbacks and cached-versus-reread fields separately checked. General aliases/lifetime/backend/helper closure not proved."
  },
  "scoped": {
    "observed": {
      "advertise_entries": 534,
      "reply_entries": 552,
      "checks": 2002,
      "parse_callbacks": 29,
      "state_callbacks": 3
    },
    "original_unexecuted_counter_prediction_matches": false,
    "corrected_counter_prediction_matches": true,
    "native_fixture_correction": {
      "status": "Source-derived preparation defect discovered before any native execution; formal phase remains frozen",
      "original_native_sha256": "2bc5314d2a03d0c5288cc4c90416b116ae0c25f8e4fc39621fcf14ed1fab62c9",
      "corrected_native_sha256": "9bd396d07bf0d2e3ff46155617f5c9bbf3b15e1590672068772c681542ca8444",
      "source_header_sha256": "c7348fab6c18ec62ff578974406aae8e78ea495f285e4f1efa1275760dbfdc92",
      "declaration": "NetBuffer.chunk[] is flexible; NetBuffer b alone contains no ChunkDesc.",
      "formal": "proofMessageUnknown/proofMessagePair construct insufficient local storage then write chunk[0]. Preserve all original formal/Eva/combined results nonpositive as invalid fixtures, including observed WP unsized-array translation abort. No formal source correction or rerun.",
      "native": "Original planned native schedule has not run and will not be represented as executed. Fresh native-only copy allocates sizeof(NetBuffer)+sizeof(ChunkDesc), checks allocation, initializes one chunk and frees it after the560-case dispatcher loop. All target/helper C/H, function bodies, contracts, ordinary paths and negative controls are unchanged.",
      "corrected_predictions": {
        "advertise_entries": 534,
        "reply_entries": 552,
        "checks": 2002,
        "parse_callbacks": 29,
        "state_callbacks": 3
      },
      "counter_delta": "One new actual allocation check; old2001 prediction retained in original plan. Counts remain predictions until execution.",
      "refinements": "Routine native fixture/tool correction, not a production or formal-domain refinement.",
      "reviewed": false,
      "accepted": false,
      "certified": false,
      "corrected_assets": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply/primary-native-fixed",
      "formal_and_original_native_inputs_preserved": true
    },
    "prediction_qualification": "Source-derived predictions are retained separately; a difference does not silently rewrite the plan or rerun native. Actual successful assertions and raw counters remain the evidence.",
    "timer_observations": [
      {
        "input_t1": 0,
        "input_t2": 0,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 0,
        "input_t2": 3,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 0,
        "input_t2": 4294967295,
        "stored_t1": 2,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 0,
        "stored_t1": 1,
        "stored_t2": 1,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 3,
        "stored_t1": 1,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 1,
        "input_t2": 4294967295,
        "stored_t1": 1,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 0,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 3,
        "stored_t1": 2,
        "stored_t2": 3,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2,
        "input_t2": 4294967295,
        "stored_t1": 2,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311530,
        "input_t2": 0,
        "stored_t1": 2863311530,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311530,
        "input_t2": 4294967295,
        "stored_t1": 2863311530,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311531,
        "input_t2": 0,
        "stored_t1": 2863311531,
        "stored_t2": 0,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 2863311531,
        "input_t2": 4294967295,
        "stored_t1": 2863311531,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967294,
        "input_t2": 0,
        "stored_t1": 4294967294,
        "stored_t2": 2147483645,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967294,
        "input_t2": 4294967295,
        "stored_t1": 4294967294,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967295,
        "input_t2": 0,
        "stored_t1": 4294967295,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      },
      {
        "input_t1": 4294967295,
        "input_t2": 4294967295,
        "stored_t1": 4294967295,
        "stored_t2": 4294967295,
        "actual_sample": 4294967280
      }
    ],
    "symbols": {
      "dhcpv6ClientParseAdvertise": true,
      "dhcpv6ClientParseReply": true,
      "dhcpv6ClientProcessMessage": true,
      "dhcpv6ClientCheckServerId": true,
      "dhcpv6ClientParseIaNaOption": true,
      "dhcpv6ClientParseIaAddrOption": true,
      "ipv6AddAddr": true,
      "ipv6GetAddrState": true,
      "netBufferGetLength": true,
      "netBufferAt": true,
      "proofObserveAdvertise": true,
      "proofObserveReply": true
    },
    "log_sha256": "2db9fd4ae265587fdc1792a8b8cd2e8d640512ef9d901b93e8c000c376e09bc2",
    "nm_sha256": "e8aaafaa76ebf319f2b33022a11fda714ddf093632848d2f15a53db520d74a23",
    "ldd_sha256": "b91c65ff2e9660fb870e5bb84b18d6c3d37451967bfb8fb6d8539bfabad697e6",
    "classification": "Finite actual parser/error/IA/address and ordinary ProcessMessage paths; source-derived wrapped timer observations are not a desired-behavior or protocol guarantee. Sparse/readonly errors, callbacks and cached-versus-reread fields separately checked. General aliases/lifetime/backend/helper closure not proved."
  }
}

These are finite source-body observations with shared target-entry counters. The ordinary ProcessMessage fixture covers its recorded one-chunk/dispatch paths; no full UDP, scheduler or network closure is claimed. Callback mutation scenarios and sparse/readonly error paths cover only their actual asserted fields and frames. Multicast backends abort if reached. Timer outputs that follow unsigned wrap are observations, not endorsements of the default-timer behavior.

Candidate-only negative controls remain separate from both-view positive runs. Their actual first fault, source/hash, access width and allocation region are recorded without converting a calling frame into a fault site or inventing an omitted width. Functional false-oracle failures are not sanitizer results.

## Findings and provenance

{
  "cursor": {
    "directory": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply-cursor-fix/fixes/dhcpv6-client-option-cursors",
    "patch_sha256": "0a7216bc2d6d13f9d74ff26edd6b15a894fc281cc21101cb58de1c8c11358310",
    "native_audit": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply-cursor-fix/audit-01/summary.json",
    "native_audit_sha256": "55e676449ec54551b265ffe8c36d95d2779c5daa73860f8982bcac8c26077ebb",
    "status": "Confirmed finite functional discrepancy and privately tested repair; no main integration or formal certification."
  },
  "T2": {
    "directory": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply/fixes/dhcpv6-reply-t2-default-observation",
    "status": "Actual wrap observation; saturation policy not implemented."
  },
  "callback_lifetime": "Admitted candidate-domain source/control holes. Arbitrary callback freeing/mutation is not promised safe; ownership/lifetime design is distinct from cursor repair.",
  "fixture_storage": "Two frozen formal local NetBuffer fixtures are invalid and nonpositive. Native corrected before first execution with real allocated flexible-array storage. No production NetBuffer change.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

The quoted preparation snapshots retain their historical status wording. Actual native observations and closed audits above supersede not-yet-observed phrases. In the historical native-scope text, callback-free denotes a callback that frees the packet, not a NULL callback.

{
  "baseline": "Fresh15-second original diagnostic baseline; both targets timed out. No baseline SDK fingerprint. First plan failed its input-pin gate before analyzer launch because an activation log was still being written; closed log and v2 plan preserved.",
  "formal": "Fixed31WP/10Eva schedule on unchanged bodies and original helper contracts. Four direct target attempts have no successful schedule. No new contract refinement or initialization/callback/clock bridge. Complete exports and solver/model qualifications are reported separately by the strict reader.",
  "invalid_formal_fixtures": {
    "status": "Source-derived preparation defect discovered before any native execution; formal phase remains frozen",
    "original_native_sha256": "2bc5314d2a03d0c5288cc4c90416b116ae0c25f8e4fc39621fcf14ed1fab62c9",
    "corrected_native_sha256": "9bd396d07bf0d2e3ff46155617f5c9bbf3b15e1590672068772c681542ca8444",
    "source_header_sha256": "c7348fab6c18ec62ff578974406aae8e78ea495f285e4f1efa1275760dbfdc92",
    "declaration": "NetBuffer.chunk[] is flexible; NetBuffer b alone contains no ChunkDesc.",
    "formal": "proofMessageUnknown/proofMessagePair construct insufficient local storage then write chunk[0]. Preserve all original formal/Eva/combined results nonpositive as invalid fixtures, including observed WP unsized-array translation abort. No formal source correction or rerun.",
    "native": "Original planned native schedule has not run and will not be represented as executed. Fresh native-only copy allocates sizeof(NetBuffer)+sizeof(ChunkDesc), checks allocation, initializes one chunk and frees it after the560-case dispatcher loop. All target/helper C/H, function bodies, contracts, ordinary paths and negative controls are unchanged.",
    "corrected_predictions": {
      "advertise_entries": 534,
      "reply_entries": 552,
      "checks": 2002,
      "parse_callbacks": 29,
      "state_callbacks": 3
    },
    "counter_delta": "One new actual allocation check; old2001 prediction retained in original plan. Counts remain predictions until execution.",
    "refinements": "Routine native fixture/tool correction, not a production or formal-domain refinement.",
    "reviewed": false,
    "accepted": false,
    "certified": false
  },
  "native_scope": {
    "status": "Preexecution native source review; not observed outcomes",
    "fixture_sha256": "2bc5314d2a03d0c5288cc4c90416b116ae0c25f8e4fc39621fcf14ed1fab62c9",
    "precise_native_scope": [
      "RapidCommit is disabled in the finite SOLICIT Reply matrix: enabled/missing/malformed Rapid Commit option cases are not exercised by this fixture. They remain in the unrestricted source/proof paths.",
      "Readonly positive case is an inactive Advertise context. A readonly packet case was proposed but is not implemented in the frozen fixture.",
      "Parse callback mode1 mutates server-ID payload and replaces context.interface with the same IAID. The source retains a cached interface for Reply address processing. The callback fixture checks the replacement interface remains byte-identical and that the state callback switches netContext; it does not explicitly assert original-interface address lifetimes in that callback case. The separate timer matrix checks original-interface lifetime writes. No general alias/reentrancy theorem.",
      "Mode2 changes state to CONFIRM during parse; subsequent Reply state reread bypasses IA parsing and server-ID copy. Advertise continues its already-selected body.",
      "Context/interface/netContext full-byte frames are checked only in the explicit guard/status matrix; callback cases assert their listed fields/interface frames and do not claim whole replacement-NetContext comparison.",
      "The positive timer matrix uses arbitrary timer/lifetime combinations to observe source arithmetic. The separate wrong-default-T2 control uses infinite valid/preferred lifetimes with finite T1=UINT32_MAX-1 and T2=0. Neither is yet an observed result.",
      "Actual ProcessMessage uses a single real NetBuffer chunk. Full UDP receive, multiple chunks, real network backends and arbitrary callback behavior remain outside the finite observations.",
      "Negative direct-call fixture base header uses msgType=REPLY even for its Advertise cases (including callback-free and false-frame controls). ParseAdvertise does not inspect msgType, and the proposed contract admits these direct calls. Do not recast these controls as a public dispatcher Advertise path or as complete protocol-valid traffic. Both-view positive Advertise callback cases use msgType=ADVERTISE.",
      "Primary parser fixtures construct clientIdLen/serverIdLen=1 with opaque one-byte values. These exercise actual low-level comparisons and parsing, not an Init-created-context or full protocol-valid-identity theorem. No DUID decoding is investigated. The separate cursor witness uses14-byte opaque identity fields but likewise does not establish full external network reachability."
    ],
    "proof_domain": "No narrowing to only these native cases. General candidate forwarding remains incomplete, so no safe API contract or helper provider is claimed.",
    "reviewed": false,
    "accepted": false,
    "certified": false
  },
  "header_model_boundaries": "Exact target C/H/private matching and all inherited C/H/private/parsed contracts are archived. NIC merged declarations, Typed union and skipped alignment/function-pointer checks, packed/copy/unsized-array/library boundaries remain attached to raw schedules; none is silently accepted as a helper certificate. Bytes is not used.",
  "time": "Actual volatile clock body retained. Fixed native samples and unsigned-wrap observations do not imply formal clock equality or safe arbitrary interference.",
  "T2_policy": {
    "status": "Source-only policy qualification; no execution or source repair",
    "source": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/dhcpv6/dhcpv6_client_fsm.c",
    "sha256": "b6ce18500e6698393a1a047486927d699d94f240fbfbc9fbbdf6982c554175f6",
    "actual_renew_semantics": "dhcpv6ClientStateRenew excludes T2==DHCPV6_INFINITE_TIME from all rebind deadline checking. Large finite T2 is instead converted to MAX_DELAY milliseconds and may trigger REBIND.",
    "original_proposal": {
      "path": "proposal.json",
      "sha256": "6b768d38edb0fe991227d90262ddf15e8b25631d3f9848b9ca9b9ee84cb24cfe"
    },
    "superseding_qualification": "The proposal to saturate finite-derived T2 to the infinity sentinel has a deliberate behavioral policy change, not merely arithmetic equivalence. Preserve finite native wrap observations separately. No infinity clamp will be promoted as the confirmed repair from those observations alone. Maximum-finite saturation is also a policy choice requiring stated timer semantics.",
    "cursor": "Independent skipped-option cursor repair can be tested without T2 policy changes.",
    "reviewed": false,
    "accepted": false,
    "certified": false
  },
  "partial_initialization": "Advertise inactive and reached wrong-xid scopes retain unused pointer/length/storage exemptions. Matching forwarding has deliberately incomplete packet/output/helper domains; admitted native holes are not rejected preconditions or a safe API contract.",
  "ordinary_callers": "Frozen formal Message fixtures invalid and nonpositive. Fresh allocated one-chunk native dispatcher fixtures are finite observations only; no UDP, scheduler, multichunk, Init-created context, arbitrary callback or network-reachability theorem.",
  "source_bound": "Snapshot body/hash evidence only. Earlier private IA_NA cursor repair is pending serialized coordinator integration; no repaired helper is substituted here. Any separately tested top-level cursor patch is a distinct source version, not a certificate for these original proofs.",
  "reporting_capture": "Fresh final recorder captures751 installed share files prospectively plus source/test inputs and maintained policy JSON/YAML/TOML/CONF checks. This does not broaden old sealed reporting captures or constitute a whole-host/Python-module freeze.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

The diagnostic baseline has no SDK fingerprint. Every separate setup/identity/proof/native phase captures all 751 installed share files and 32,376 SDK/toolchain files. This is not a whole-host, Python-module or arbitrary dynamic-library freeze. Full C/H/private/parsed contracts, exact actual commands, source/body identities and literal multiline CSV rows are preserved.

The first replay draft and render01 preview are preserved as superseded reporting history: they named the original native fixture, which never ran. This publication points to the corrected native entrypoint and native-preflight; no proof/native/validator/test was repeated for this reporting-only change.

Replay and explicit-path read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply/REPLAY-native-fixed.md`. Solver verdict variance is allowed while checking successful goal identities. Raw failure histories and prior seals remain immutable.
