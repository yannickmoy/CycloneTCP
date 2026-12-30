# DHCPv6 User Class and Domain Search List investigation

Local source-bound package. Reviewed/accepted/certified are all false. No production/model change.

Both entry-domain candidates require an object pointer, readable initialized length, payload entry readability/initialization only when nonzero, and level<7. Neither reads code; unused code remains unconstrained. No input writability or blanket separation. Entry initialization is conservative: a real logging callback may initialize payload before its eventual read. Entry storage is also conservative for a callback that shrinks a positive length to zero before the array invocation. Such an absent-entry-payload case is excluded by this candidate; the native shrink fixture retains its allocated initialized backing and does not isolate that source-derived legitimate case.

Both functions log the header before rereading live length for actual debugDisplayArray. The header length can differ from the array argument after a callback. Actual array uses cached data/length and logs each row prefix before byte reads. Entry requirements do not imply callback preservation of lifetime/extent. Native first-callback free, array-prefix free and growth controls are admitted candidate-domain holes under real libc callbacks, not rejected-precondition successes or externally reachable defects.

Actual noRTOS empty bodies and existing endian arithmetic C/H contract are selected independently. The reused array candidate gives zero-length no-write/termination with unused pointers unconstrained, and guarded nonempty entry storage without bounded effects or general termination. Exact prior candidate revisions were checked against current C/H source/profile/domain; no prior successful provider certificate is transferred. Immutable lane catalog is not project-wide canonical reuse; root owns publication/invalidation and broader consumer inventory.

Installed Variadic fprintf stream-data frames, Typed flexible-array/cast and Stronger warnings, skipped alignment/function-pointer checks and libc contracts remain qualifications. They do not model arbitrary glibc cookie side effects. Original weak contracts and entry-domain candidates are different theorems. Normal-return postconditions do not establish later memory safety or termination. No initialization/clock bridge, fake successful provider or installed-model edit.

Ordinary formal caller allocates two zero-length options with actual User Class/Domain List codes15/24, retaining malloc failure, and executes real DumpOptions at level0. The dispatcher rereads length after target return. Unchanged whole-TU strict native format failures (PRIuSIZE/%u versus size_t) are retained; Frama-C inserts unsigned-int casts. Ordinary caller WP/Eva is translated-call evidence only; native dispatcher execution is skipped, never substituted.

Native direct original/candidate bodies preserve executable source except entry observers, with actual noRTOS/endian/array and libc. Finite cases cover readonly inputs, both sparse unused-code cases, zero/max payload lengths, chosen callback length/payload mutations, cached-array length, final-row free and actual EIO. Code mutation0→0x1234 has a discriminating check. Callback initialization before first byte read is outside conservative candidate entry initialization. Native PRIu16/PRIX8 u/X versus Frama hu/hhX is explicit. Actual malloc success in finite checks is not a universal allocation guarantee.

Preparation retains the inherited fixture-local GNU errno error_t alias. All recorded preparation and phase results are preserved. No substantive refinement is promoted from predecessor work; this batch uses its own exact candidates and fresh final modes. A plan-copy preparation check initially omitted target-specific ACSL filename substitutions and failed before writing the execution plan or invoking a child; the corrected plan only maps existing current files. Retrospective failure metadata is not a recorded-reader capture.

Fresh diagnostic15s original baseline has no automatic SDK fingerprint. Every separate parse/preflight/Eva/WP/native phase captures all751 installed share files and32376 SDK files, actual tools/commands and source/profile inputs. This is not a whole-host/dynamic-library/Python-module freeze.

Assessment actual-body Eva/From is inspected before callee-first modular WP. Fresh final actual-body Eva→WP and independent WP use the same final snapshot; assessment is not relabelled final. Supporting helper results, finite callers and selected targets remain separate. Dead/pruned paths and absence from helper-inclusive exported schedules are not body/caller coverage. The first scheduled Eva obstruction is retained_marker Unknown in the noRTOS caller; zero_frame Unknown is another fixture relation. Symbolic endian and array-loop/frame Unknowns are separate. The recorded overview originally emphasized the latter; a hash-bound qualification retains the exact earlier raw warnings without altering the inspection or analysis.

Exact nonempty unique two-/four-field goal keys, boolean passed/Valid agreement, actual ordered argv, literal seven-column CSV multiline continuations, From rows and raw model warnings are retained. Empty, missing, interrupted, malformed or failed exports are nonpositive. Console terminating/unreachable categories are separate from exported obligations; no synthesized identities. Nonempty array-frame assertions are conjectures under arbitrary cookie mutation, not solely solver incompleteness.

## Exact WP exports

| Phase / selection | Valid / exported | Exit |
| --- | --- | --- |
| assess-wp-01 / helper-noRTOS | 2/2 | 0 |
| assess-wp-01 / helper-endian | 2/2 | 0 |
| assess-wp-01 / helper-array | 46/68 | 0 |
| assess-wp-01 / false-noRTOS | 0/2 | 0 |
| assess-wp-01 / false-array | 0/1 | 0 |
| assess-wp-01 / target-original | 10/30 | 0 |
| assess-wp-01 / target-entry | 24/36 | 0 |
| assess-wp-01 / false-target | 0/2 | 0 |
| assess-wp-01 / missing | 16/39 | 0 |
| assess-wp-01 / false-post | 12/19 | 0 |
| assess-wp-01 / proofNoRtos-modular | 3/3 | 0 |
| assess-wp-01 / proofEndian-modular | 3/3 | 0 |
| assess-wp-01 / proofArrayZero-modular | 4/6 | 0 |
| assess-wp-01 / proofArrayBytes-modular | 14/19 | 0 |
| assess-wp-01 / proofUserZero-modular | 7/7 | 0 |
| assess-wp-01 / proofDomainZero-modular | 7/7 | 0 |
| assess-wp-01 / proofUserBytes-modular | 9/15 | 0 |
| assess-wp-01 / proofDomainBytes-modular | 9/15 | 0 |
| assess-wp-01 / proofOptionsPair-modular | 10/18 | 0 |
| assess-wp-01 / proofNoRtos-combined | 26/34 | 0 |
| assess-wp-01 / proofEndian-combined | 27/35 | 0 |
| assess-wp-01 / proofArrayZero-combined | 35/36 | 0 |
| assess-wp-01 / proofArrayBytes-combined | 41/52 | 0 |
| assess-wp-01 / proofUserZero-combined | 30/30 | 0 |
| assess-wp-01 / proofDomainZero-combined | 30/30 | 0 |
| assess-wp-01 / proofUserBytes-combined | 34/42 | 0 |
| assess-wp-01 / proofDomainBytes-combined | 34/42 | 0 |
| assess-wp-01 / proofOptionsPair-combined | 29/29 | 0 |
| final-wp-01 / dhcpv6DumpUserClassOption-independent | 12/18 | 0 |
| final-wp-01 / dhcpv6DumpDomainListOption-independent | 12/18 | 0 |
| final-wp-01 / proofUserZero-combined | 30/30 | 0 |
| final-wp-01 / proofDomainZero-combined | 30/30 | 0 |
| final-wp-01 / proofUserBytes-combined | 34/42 | 0 |
| final-wp-01 / proofDomainBytes-combined | 34/42 | 0 |
| final-wp-01 / proofOptionsPair-combined | 29/29 | 0 |

## Native observations

{
  "native-01": {
    "original": {
      "checks": 2031,
      "user_class": 82,
      "domain_list": 82,
      "array": 165,
      "swaps": 328,
      "suspend": 1339091,
      "resume": 1339091,
      "nm_sha256": "13e8d5ae6b05a9ea539cc32275ecdee8b6217200b00b9b6968a5c041931cbb4a",
      "ldd_sha256": "5c77cf418ed05f2fc3b2bf608fa9a889241e3e2c2cf87c1afd7ae873dfbd104d",
      "qualification": "Finite unchanged direct-body observations only. Both variants exercise readonly input, sparse unused code, chosen real callback mutations, exact bytes/output and real EIO. First-callback payload initialization lies outside the conservative entry initialization candidate. No arbitrary callback/library-model theorem or ordinary dispatcher runtime."
    },
    "entry": {
      "checks": 2031,
      "user_class": 82,
      "domain_list": 82,
      "array": 165,
      "swaps": 328,
      "suspend": 1339091,
      "resume": 1339091,
      "nm_sha256": "13e8d5ae6b05a9ea539cc32275ecdee8b6217200b00b9b6968a5c041931cbb4a",
      "ldd_sha256": "80ca2d3dd224e4a3f81a4dc7209bfa06f9b7399d9b9eb7ef575ab04723c6a75e",
      "qualification": "Finite unchanged direct-body observations only. Both variants exercise readonly input, sparse unused code, chosen real callback mutations, exact bytes/output and real EIO. First-callback payload initialization lies outside the conservative entry initialization candidate. No arbitrary callback/library-model theorem or ordinary dispatcher runtime."
    }
  }
}

All candidate-only excluded controls and admitted callback/extent holes remain in the result and validation summary with actual first-fault file/line/hash/literal and access/region geometry. Missing, ineffective or unmatched controls are nonpositive.

## Replay and provenance

`/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain-final-selected/prepare_replay.py --baseline FRESH_BASELINE --assets /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain --out FRESH_OUTPUT` emits portable commands; `--execute` runs them. The read-only validator uses explicit phase/SDK paths and `--reference /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain/final-validation/goal-keys.json` for exact four-field goal comparison with solver variance.

Candidate revisions and source-scanned consumers: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain/final-audit/contract-revision-consumers.json`. Source/preprocessing/parsed C-H audit: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain/final-audit/source-audit.json`. Validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-user-domain/final-validation/summary.json`. First31 policy/15 feature tests passed; all41 prior seals preserved.

Next source-only preparations: Status Code and DNS Recursive Name Server; fresh queue/dedup/current-contract resolution before activation.
