# DHCPv6 Generic and Interface ID source-bound investigation

Local self-reviewed package; reviewed/accepted/certified are all false. Two selected functions, with actual array/endian/no-RTOS and ordinary dispatcher bodies as supporting dependencies. No production/model change.

Both entry-domain candidates require a readable initialized length, object pointer, entry payload only for nonzero length, and level<7. Generic additionally reads code; InterfaceId deliberately permits unused uninitialized code. No writable input or blanket separation is imposed. Entry payload initialization is conservative: a callback may legitimately initialize it before the actual read.

Both targets log first, then reread live length and pass the payload pointer to actual debugDisplayArray. The header uses pre-callback values, while array length may differ. The array caches its arguments and logs each row prefix before reading its bytes. Entry conditions do not establish later callback lifetime/extent safety; any admitted native free/growth controls are candidate-domain holes, not rejected-precondition successes or external-reachability claims.

Actual no-RTOS and endian bodies are independently selected. Existing C/H endian contract is unchanged. The array candidate states only guarded entry storage and the zero-length no-write/termination branch; nonempty effects/termination remain unrestricted. Installed Variadic fprintf frames and models are explicit assumptions and do not cover arbitrary glibc cookie side effects. Helper results are separate from target/caller closure.

Original weak targets and new guarded candidates are different theorems. Broad normal-return assertions do not imply memory safety across real logging callbacks. No successful provider, initialization bridge, clock premise, or production/installed-model repair was introduced.

The single final caller-only annotation refinement explicitly permits logging termination/exits and removes two post-call uninitialized-code conjectures. All runtime tokens, target/helper contracts and input paths remain unchanged; normal-return assertions stay. Initial caller fixture default termination/exit goals are not guaranteed by logging targets that permit nontermination/exits. Nonempty array-frame and post-call uninitialized-code assertions are also unproved conjectures under arbitrary cookie mutations, not merely prover incompleteness. Actual DumpOptions is retained in formal caller contexts, with two real zero-length allocated options and a legitimate malloc-null path. It rereads option length after dispatch. Whole-TU strict native compilation fails unchanged PRIuSIZE/%u versus size_t diagnostics in DumpOptions/Auth; Frama-C inserts an unsigned-int cast. Ordinary caller WP/Eva are translated diagnostics; ordinary native dispatcher execution is skipped, never substituted.

Native mode4 writes code=0 over an initial code=0: this is idempotent and does not discriminate a changed cached code value. Positive malloc checks observe actual resources only; no universal allocation guarantee. Original and candidate direct native bodies are source-exact apart from entry observers. Native PRIu16/PRIX8 macros differ from Frama-C forms (u/X versus hu/hhX). Finite byte/output/frame observations and chosen cookie callbacks are not a general callback or stdio-model theorem. Zero-length target still logs; only zero-length array helper avoids all reads/logging.

Preserved preparation history: native v1/v2 preexecution source review corrected last-row-free and outer-lock counter predictions; first strict native fixture failed GNU errno error_t typedef conflict. Fresh primary-fixed changes only a fixture-local typedef alias. Two setup readers failed import-path and absent-original-contract assumptions; corrected reader records empty originals. No analysis retry or source/domain refinement is implied.

Baseline is fresh diagnostic15s with empty automatic SDK fingerprint. Every separate setup/preflight/assessment/native/final phase captures full751 installed files and32376 SDK files. This is not a whole-host/dynamic-library/Python-module freeze.

Updated LEANin is pinned. Canonical C/H contracts were resolved before generation; the immutable local catalog is shared by target/caller views. Assessment Eva precedes modular WP. Fresh final Eva→WP and independent WP use the same final candidate snapshot; assessment is not relabelled final. Project publication/invalidation and exhaustive shared-helper consumers remain root-owned infrastructure gaps.

Typed flexible-array size/cast warnings and Stronger-marked goals remain model-qualified diagnostics, alongside skipped alignment/function-pointer checks. Console termination/unreachable categories are retained separately from unique exported schedules; no synthetic goal identities. All reports remain reviewed=false, accepted=false, certified=false. Exact nonempty four-field goals, boolean passed/Valid agreement, literal seven-column CSV continuations and raw warnings are retained. Empty, failed, interrupted and missing exports are nonpositive. Dead paths and function-specific absence from helper-inclusive combined schedules are not caller/body coverage.

## Exact WP exports

| Phase / selection | Valid / exported | Exit |
| --- | --- | --- |
| assess-wp-01 / helper-noRTOS | 2/2 | 0 |
| assess-wp-01 / helper-endian | 2/2 | 0 |
| assess-wp-01 / helper-array | 46/68 | 0 |
| assess-wp-01 / false-noRTOS | 0/2 | 0 |
| assess-wp-01 / false-array | 0/1 | 0 |
| assess-wp-01 / target-original | 10/32 | 0 |
| assess-wp-01 / target-entry | 26/38 | 0 |
| assess-wp-01 / false-target | 0/2 | 0 |
| assess-wp-01 / missing | 22/49 | 0 |
| assess-wp-01 / false-post | 13/20 | 0 |
| assess-wp-01 / proofNoRtos-modular | 3/3 | 0 |
| assess-wp-01 / proofEndian-modular | 3/3 | 0 |
| assess-wp-01 / proofArrayZero-modular | 4/6 | 0 |
| assess-wp-01 / proofArrayBytes-modular | 14/19 | 0 |
| assess-wp-01 / proofGenericZero-modular | 6/9 | 0 |
| assess-wp-01 / proofInterfaceZero-modular | 5/8 | 0 |
| assess-wp-01 / proofGenericBytes-modular | 10/20 | 0 |
| assess-wp-01 / proofInterfaceBytes-modular | 9/18 | 0 |
| assess-wp-01 / proofOptionsPair-modular | 10/20 | 0 |
| assess-wp-01 / proofNoRtos-combined | 26/34 | 0 |
| assess-wp-01 / proofEndian-combined | 27/35 | 0 |
| assess-wp-01 / proofArrayZero-combined | 35/36 | 0 |
| assess-wp-01 / proofArrayBytes-combined | 41/52 | 0 |
| assess-wp-01 / proofGenericZero-combined | 30/32 | 0 |
| assess-wp-01 / proofInterfaceZero-combined | 28/30 | 0 |
| assess-wp-01 / proofGenericBytes-combined | 34/44 | 0 |
| assess-wp-01 / proofInterfaceBytes-combined | 34/44 | 0 |
| assess-wp-01 / proofOptionsPair-combined | 29/31 | 0 |
| final-wp-01 / dhcpv6DumpGenericOption-independent | 14/20 | 0 |
| final-wp-01 / dhcpv6DumpInterfaceIdOption-independent | 12/18 | 0 |
| final-wp-01 / proofGenericZero-combined | 31/31 | 0 |
| final-wp-01 / proofInterfaceZero-combined | 30/30 | 0 |
| final-wp-01 / proofGenericBytes-combined | 34/42 | 0 |
| final-wp-01 / proofInterfaceBytes-combined | 34/42 | 0 |
| final-wp-01 / proofOptionsPair-combined | 29/29 | 0 |

## Native evidence

{
  "native-01": {
    "original": {
      "checks": 2023,
      "generic": 81,
      "interface": 82,
      "array": 164,
      "swaps": 407,
      "suspend": 1339089,
      "resume": 1339089,
      "nm_sha256": "7965bd07a52be9735ea517b3e313b6b6578103ec18cf0a23990825a17427980d",
      "ldd_sha256": "216d2717319dc50763a810face4e19946f1865bf36e6a92d5da7d077b126938f",
      "qualification": "Finite unchanged direct-body observations only. Both variants exercise readonly input, sparse unused code, chosen real callback mutations, exact bytes/output and real EIO. First-callback payload initialization lies outside the conservative entry initialization candidate. No arbitrary callback/library-model theorem or ordinary dispatcher runtime."
    },
    "entry": {
      "checks": 2023,
      "generic": 81,
      "interface": 82,
      "array": 164,
      "swaps": 407,
      "suspend": 1339089,
      "resume": 1339089,
      "nm_sha256": "7965bd07a52be9735ea517b3e313b6b6578103ec18cf0a23990825a17427980d",
      "ldd_sha256": "7c186ae123b383baa5da43985730c29d282e8a91e7640e5b752abdb706983aca",
      "qualification": "Finite unchanged direct-body observations only. Both variants exercise readonly input, sparse unused code, chosen real callback mutations, exact bytes/output and real EIO. First-callback payload initialization lies outside the conservative entry initialization candidate. No arbitrary callback/library-model theorem or ordinary dispatcher runtime."
    }
  }
}

Candidate-only excluded controls and admitted callback/extent holes, with actual first-fault source/width/region attribution, are retained in the result and validation summary. Failed or ineffective controls stay nonpositive. Full literal seven-column CSVs, multiline continuations, From rows and warnings remain raw and hash-bound.

## Replay and provenance

Use `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface-final-selected/prepare_replay.py --baseline FRESH_BASELINE --assets /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface --out FRESH_OUTPUT` to emit the exact phase commands; add `--execute` to run sequentially. Run the read-only `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface-final-selected/validate_replay.py` with explicit matching phase/SDK paths and `--reference /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface/final-validation/goal-keys.json` to compare goal identities while allowing solver variance.

Candidate revisions and source-scanned consumers: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface/final-audit/contract-revision-consumers.json`. Source/preprocessing/parsed C-H audit: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface/final-audit/source-audit.json`. Validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-generic-interface/final-validation/summary.json`. First31 policy/15 feature tests passed; all39 prior seals preserved.

Next source-only preparations are Vendor Class and Vendor Specific Information logging; fresh queue/dedup and contract resolution required before activation.
