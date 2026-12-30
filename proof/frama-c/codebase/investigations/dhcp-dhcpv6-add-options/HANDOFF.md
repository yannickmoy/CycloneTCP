# Repaired DHCPv6 append pair

Self-reviewed local submission. Reviewed, accepted and certified remain false; both functions remain unaccepted. No production executable change was made.

The full candidates preserve NULL/count/short-message/null-payload/oversized/capacity error order, readonly storage on early returns and arbitrary pointers that are not accessed. SubOption reads the base length only after those guards and writes it only after the 16-bit length check. Packed/effective-type alias assumptions remain unproved; an admitted storage layout is not automatically a portable-C-valid object layout. Count/tail/source storage and copy separation are guarded by the actual append branch. Header-source and count/output aliases remain admitted. The later count reread requires initialization only for copied source bytes that overlap it, with earlier header writes accounted for. A separate object-boundary requirement covers the reached base-length read; unused base storage stays unconstrained.

The unproved candidate specifies error returns, returned location, wire header/base lengths, conditional count changes and bounded frames. Actual payload bytes are checked by finite native oracles; the candidate does not provide a complete universal payload-value theorem. Size and alias checks concern C memory behavior, not validity of every constructed protocol message.

## Exact exports

Successful nonempty schedules only; incomplete attempts remain diagnostics. Full goal identities, per-function/RTE counts, literal seven-column CSVs, warning text and actual argv are preserved in the recorded validation.

| Phase / selection | Valid / exported |
| --- | --- |
| proof-01/helper | 1/2 |
| proof-01/independent-dhcpv6AddOption | 194/218 |
| proof-01/independent-dhcpv6AddSubOption | incomplete; exit -9, timeout=True |
| proof-01/modular-callers | incomplete; exit 1, timeout=False |
| proof-01/combined-proofAppend | 370/387 |
| proof-01/combined-proofSubOption | 291/302 |
| proof-01/combined-proofErrors | incomplete; exit -9, timeout=True |
| proof-01/combined-proofCountAlias | 371/388 |
| proof-01/ordinary-client | incomplete; exit 1, timeout=False |
| proof-01/ordinary-relay | incomplete; exit -9, timeout=True |
| proof-01/false-dhcpv6AddOption | 4/16 |
| proof-01/false-dhcpv6AddSubOption | 5/20 |
| proof-01/missing-requirements | incomplete; exit 1, timeout=False |
| macro-proof-01/helper | 2/2 |
| macro-proof-01/arithmetic-equivalence | 5/7 |
| macro-proof-01/independent-dhcpv6AddOption | 194/218 |
| macro-proof-01/independent-dhcpv6AddSubOption | incomplete; exit -9, timeout=True |
| macro-proof-01/modular-callers | incomplete; exit 1, timeout=False |
| macro-proof-01/combined-proofAppend | 48/49 |
| macro-proof-01/combined-proofSubOption | 138/138 |
| macro-proof-01/combined-proofErrors | incomplete; exit -9, timeout=True |
| macro-proof-01/combined-proofCountAlias | 49/50 |
| macro-proof-01/combined-proofCountCopyAlias | 49/50 |
| macro-proof-01/ordinary-client | incomplete; exit 1, timeout=False |
| macro-proof-01/ordinary-relay | incomplete; exit -9, timeout=True |
| macro-proof-01/false-dhcpv6AddOption | 4/16 |
| macro-proof-01/false-dhcpv6AddSubOption | 5/20 |
| macro-proof-01/missing-requirements | incomplete; exit 1, timeout=False |
| macro-inventory-01/qed-dhcpv6AddOption | 152/218 |
| macro-inventory-01/qed-dhcpv6AddSubOption | 286/410 |

## Native observations

- native-01/original: PASS calls=287100 checks=1213917 readonly=2 count_alias=2 header_source=2 endian=65536
- native-01/view: PASS calls=287100 checks=1213917 readonly=2 count_alias=2 header_source=2 endian=65536
- macro-native-01/original: PASS calls=287102 checks=1213925 readonly=2 count_alias=2 header_source=2 endian=65536 count_copy_alias=2
- macro-native-01/view: PASS calls=287102 checks=1213925 readonly=2 count_alias=2 header_source=2 endian=65536 count_copy_alias=2

## Qualifications

- Both APIs remain unaccepted. Exact successful exports, model errors, timeouts, missing reports and per-function RTE counts are separate; no zero-goal or failed export is a certificate.
- The refined independent helper is 2/2 under its exact macro contract; the separate arithmetic-equivalence caller retains both arithmetic and returned-scalar initialization obligations. The copied-count Eva context computes11 and validates its two assertions, but the interior-pointer base_object call requirement remains Unknown. These are separate from general caller closure.
- Initial arithmetic swapInt16 postcondition remains unproved. The refinement uses the actual uint16_t SWAPINT16 expression and reruns the real helper independently. A separate arithmetic-equivalence assertion is not silently assumed if unresolved.
- Packed flexible-array objects, returned pointers, byte/signed-byte casts, memcpy storage/initialization/frame obligations and Typed warnings remain explicit. Neither native tests nor a body subset validates installed models or arbitrary callers.
- Source-level call counters are completed C call sites, not instrumented machine function entries. Header/count overlap observations do not establish portable effective-type compatibility or Typed separation. The new copied-count case uses typed size_t source/destination with separate header storage; its arithmetic wraps SIZE_MAX+12 to11 in the measured x86_64 profile.
- The count is reread with += after output writes. Count/output aliases are retained, and old-count/capacity conclusions are conditional on disjoint storage. Native alias observations may produce large counts and are not ordinary protocol reachability claims.
- The initial SubOption contract required only field storage on the reached base-length error path. The refinement adds object_pointer(baseOption) under exactly the reached field-read guard to rule out a fabricated base before allocation. No native failure is inferred from this source/provenance domain qualification; base code remains unread and need not be initialized.
- No full universal payload-value postcondition is claimed. Copying indeterminate bytes is permitted except where they would invalidate the later count reread; actual byte-copy observations are finite and separate.
- C/H/private candidate texts match. Original weak public target declarations still coexist in Frama-C; both normalized target definitions retain terminates true, with merge warnings and both exits clauses preserved. This is not a claim that the original public header itself contains the candidate.
- Initial combined selections included both target bodies, even for one-target fixtures; uncalled-body obligations are not finite caller coverage. Refined combined selections follow the actual fixture call chain. Saved Eva states are fresh per candidate; no historical state/provider transfer.
- Ordinary client/relay source WP retains real allocation/network/helper and initialization boundaries. Refined strict client syntax fails on five existing unused-parameter warnings under -Werror; relay strict syntax passes. Neither ordinary caller is executed natively. Initial parse-only checks remain separate.
- Finite From results use actual bodies and supported -deps/-show-indirect-deps/-from-verify-assigns. Targets propose no universal explicit From clause; helper value-dependence remains separately classified.
- Seven candidate-only native controls are evaluated by actual diagnostics, source/frame and width/region when reported. Nonzero exit alone is insufficient; an ineffective control stays nonpositive. Partial Valid false-post splits never validate a false theorem.
- Baseline has an empty SDK fingerprint. Every separate setup/proof/native phase is wrapped from start with all 751 installed share files and 32,376 SDK/toolchain files. Capture scope is declared and is not a whole-host/Python-module freeze.
- Initial assigns-location syntax, multi-assert comment, private include cycle and strict fixture-indentation failures remain immutable. Corrections changed preparation tooling/annotations only. Inherited annotations.patch files describe their historical primary version; the final source audit generates the current patch against the repaired captured baseline.
- No production executable/model/config change, fabricated successful provider, initialization bridge, timeout increase or new implementation-defect claim. Existing repaired capacity/null-count/base-length issues are reconciled with fixes/dhcp-runtime-boundaries-20261228.

## Replay

Generate a fresh explicit baseline with run_baseline.py --assets --out. Run launch.py setup/proof/native (or a mapped Qed-only inventory) with --assets, --candidate and fresh --out; it resolves the source/profile roots from cwd and wraps each phase in capture_native_sdk.py. Substantive limits remain 120 seconds wall, one second per prover and one analyzer/prover job. Baseline diagnostics use 15 seconds. Choose the exact initial/corrected/refined asset version; preserve failed histories.

The read-only final validator accepts --baseline, repeated --phase, --assets and a fresh --out. It performs no proof/test rerun and permits genuine solver-result variance. It validates successful nonempty schedules, boolean verdicts, unique two/four-field identities, literal CSV continuations, actual argv, native symbols/outputs/controls and current before/after hashes. Its invocation and source/audit/test/render tools are separately recorded.

The current patch is against the repaired captured dirty baseline. The source/profile/Why3/tool/model/header manifests and declared SDK roots accompany every phase. The first 31 policy and 15 feature tests ran after the analysis/native freezes. Repaired capacity/null-count/base-wire-length defects remain linked to the dedicated fixes record; model, candidate and fixture gaps are not relabeled as new code defects. Next reserved work is repaired dhcpv6GetOption and dhcpv6DumpOroOption, after current local sealing.

## Control classifications

- proof-01/false-dhcpv6AddOption: false property did not close; partial Valid split goals are not a false theorem.
- proof-01/false-dhcpv6AddSubOption: false property did not close; partial Valid split goals are not a false theorem.
- proof-01/export: incomplete missing-requirement batch; no clause-control result.
- native-01/negative-count-read: excluded-domain runtime diagnostic.
- native-01/negative-tail: excluded-domain runtime diagnostic.
- native-01/negative-payload: excluded-domain runtime diagnostic.
- native-01/negative-base-read: excluded-domain runtime diagnostic.
- native-01/negative-base-short: excluded-domain runtime diagnostic.
- native-01/negative-count-write: excluded-domain runtime diagnostic.
- native-01/negative-overlap: excluded-domain runtime diagnostic.
- macro-proof-01/false-dhcpv6AddOption: false property did not close; partial Valid split goals are not a false theorem.
- macro-proof-01/false-dhcpv6AddSubOption: false property did not close; partial Valid split goals are not a false theorem.
- macro-proof-01/export: incomplete missing-requirement batch; no clause-control result.
- macro-native-01/negative-count-read: excluded-domain runtime diagnostic.
- macro-native-01/negative-tail: excluded-domain runtime diagnostic.
- macro-native-01/negative-payload: excluded-domain runtime diagnostic.
- macro-native-01/negative-base-read: excluded-domain runtime diagnostic.
- macro-native-01/negative-base-short: excluded-domain runtime diagnostic.
- macro-native-01/negative-count-write: excluded-domain runtime diagnostic.
- macro-native-01/negative-overlap: excluded-domain runtime diagnostic.
