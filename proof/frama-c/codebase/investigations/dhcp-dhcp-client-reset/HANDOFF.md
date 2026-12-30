# DHCP ResetConfig source-bound investigation

Local self-reviewed package; reviewed/accepted/certified are all false. One selected function, with actual LinkChange and no-RTOS lock bodies as supporting dependencies. No production/model change.

Candidate guards only three reached input fields and selected output storage; automatic DNS writable only when manual flag is zero. Explicit flag/address separation excludes some otherwise potentially value-preserving overlaps. No minimal-domain or arbitrary-alias theorem.

Target caches interface/index before writes, then rereads manual flag. Postconditions use old cached values. Target itself has no callback, clock, allocation or helper call.

Existing broader contract and new field-level candidate are different theorems. Existing independent green results do not prove weaker requirements. In assessment the open first-load pointer-value goal required the loaded interface be NULL or a valid object; offset-field validity did not close it in that Typed run. Final verdicts are recorded independently below.

Automatic DNS From computes SELF and cannot validate the candidate direct-dependency clause. Parameterized entry requirements and guard-value precision can remain Unknown; Dead/pruned paths are not coverage. RTE alignment/function-pointer checks skipped by installed Typed model remain explicit.

Ordinary LinkChange has cached interface versus reread context/state/callback/netContext ordering. General callback lifetime/alias/frame behavior and lock helper clauses remain open; empty no-RTOS helper schedules are nonpositive. Finite native mutation/free controls are not successful helper providers.

Both native variants use unchanged bodies with entry observers only. Readonly context/unused-DNS cases are finite OS observations, not proof of ACSL permission equivalence. Candidate-only excluded-input controls are separate from the ordinary-caller callback-free lifetime boundary and deliberate false oracle.

Initial observer-parameter typo was corrected only in fresh copies before separate compilation/analysis; original source/map and exact diff retained. No production or installed model edits.

Baseline is fresh diagnostic15s with empty automatic SDK fingerprint. Every separate setup, assessment, native and final phase captures full751 installed files and32376 SDK files. This is not a whole-host/dynamic-library/Python-module freeze.

New LEANin guidance is pinned. Assessment is not relabelled final: separate final Eva→WP and independent WP consume unchanged candidate clauses. Lane-private revision/consumer manifests are not project-wide canonical publication; root owns catalog integration/invalidation and reusable-pipeline infrastructure checks.

All reports remain reviewed=false, accepted=false, certified=false. Solver verdict variance is allowed only with exact successful nonempty four-field goal identities; failed/empty/missing exports remain diagnostic.

## Exact WP exports

| Phase / selection | Valid / exported | Exit |
| --- | --- | --- |
| proof-01 / target-original | 89/89 | 0 |
| proof-01 / target-entry | 80/81 | 0 |
| proof-01 / ordinary-link | no complete nonempty export | -9 |
| proof-01 / helper-locks | 8/10 | 0 |
| proof-01 / helper-empty | no complete nonempty export | 0 |
| proof-01 / false-target | 0/2 | 0 |
| proof-01 / missing | 22/32 | 0 |
| proof-01 / false-post | 8/9 | 0 |
| proof-01 / proofAutomatic-modular | 16/19 | 0 |
| proof-01 / proofManual-modular | 11/11 | 0 |
| proof-01 / proofSparse-modular | 9/11 | 0 |
| proof-01 / proofLinkRunning-modular | 0/5 | 0 |
| proof-01 / proofLinkStopped-modular | 0/6 | 0 |
| proof-01 / proofAutomatic-combined | 25/27 | 0 |
| proof-01 / proofManual-combined | 38/40 | 0 |
| proof-01 / proofSparse-combined | 12/14 | 0 |
| proof-01 / proofLinkRunning-combined | 22/26 | 0 |
| proof-01 / proofLinkStopped-combined | 50/54 | 0 |
| modular-final-01 / target-entry | 80/81 | 0 |
| modular-final-01 / proofAutomatic-combined | 17/17 | 0 |
| modular-final-01 / proofManual-combined | 30/30 | 0 |
| modular-final-01 / proofSparse-combined | 4/4 | 0 |

## Native evidence

{
  "native-01": {
    "original-native": {
      "checks": 1672,
      "direct": 324,
      "ordinary": 49,
      "resets": 348,
      "links": 49,
      "events": 32,
      "nm_sha256": "dc7620df62063aafbb9db07b17eb18245cec8a75a1572e88023f1121a8fdd2fd",
      "ldd_sha256": "c07e40f9872a92f0d2ccef98c959ce4d3eb66160d480fc8c83400ab55dc0bce0",
      "qualification": "Finite unchanged-body observations only. Both variants exercise partial initialization, readonly context and unused DNS, exact byte frames and chosen real callback mutations. No arbitrary callback/lifetime or OS/ACSL-permission equivalence theorem."
    },
    "entry-native": {
      "checks": 1672,
      "direct": 324,
      "ordinary": 49,
      "resets": 348,
      "links": 49,
      "events": 32,
      "nm_sha256": "dc7620df62063aafbb9db07b17eb18245cec8a75a1572e88023f1121a8fdd2fd",
      "ldd_sha256": "2bd9bdc82150ed493e0e486f99e2e2d222b4a5801f2c612e3e0b0a4ecb6cd5a5",
      "qualification": "Finite unchanged-body observations only. Both variants exercise partial initialization, readonly context and unused DNS, exact byte frames and chosen real callback mutations. No arbitrary callback/lifetime or OS/ACSL-permission equivalence theorem."
    }
  }
}

Candidate-only controls and source/width/region attribution are in the result and validation summary. Failed or ineffective controls stay nonpositive. Full literal seven-column CSVs, multiline continuations, From rows and warnings remain raw and hash-bound.

## Replay and provenance

Use `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset-final-selected/prepare_replay.py --baseline FRESH_BASELINE --assets /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset --out FRESH_OUTPUT` to emit the exact phase commands; add `--execute` to run sequentially. Run the read-only `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset-final-selected/validate_replay.py` with explicit matching phase/SDK paths and `--reference /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset/final-validation/goal-keys.json` to compare goal identities while allowing solver variance.

Candidate revision and source-scanned consumers: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset/final-audit/contract-revision-consumers.json`. Source/preprocessing/parsed C-H audit: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset/final-audit/source-audit.json`. Validation: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-client-reset/final-validation/summary.json`. First31 policy/15 feature tests passed; all38 prior seals preserved.

The next prepared targets are DHCPv6 Generic and Interface ID option logging, subject to fresh queue/dedup and canonical-contract resolution.
