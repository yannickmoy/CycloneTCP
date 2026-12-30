# DHCPv6 Status Code logging: private repair and qualified proof investigation

The unchanged logger passes a length-delimited status message to `%s`. Real-library native controls confirmed over-reads for an accepted empty message and an accepted nonterminated message. The private repair caches the validated message extent and logs a bounded character sequence, preserving the first-NUL cutoff. Main integration is coordinator-owned. The selected function remains **unaccepted/unproved**; all reviewed/accepted/certified flags are false.

## Implementation and native checks

The empty payload produces a 1-byte read at the end of a 6-byte option allocation; nonterminated `ABC` produces a reported 4-byte read at the end of a 9-byte allocation. Both first faults are in the library formatting checker, with the exact target `%s` callsite and source hash recorded. There are no callbacks and all actual input bytes are initialized. This is direct-target evidence, not a remote-reachability claim.

The corrected original output oracle passed 9 checks; rejected lengths 0/1 passed 5. The first oracle failure is preserved. The repaired actual body passed 784 exact-output/frame cases and 9,409 checks, covering empty, nonterminated, NUL positions, maximum 65,535 wire length, 32,767/32,768 message-size boundaries, all 7 valid levels and known/unknown codes. Actual `/dev/full` produces a real stream error while retaining NO_ERROR, as before. The false oracle exits 40. No successful backend replacement was used. Logging call/lock frequency changes; arbitrary callback lifetime is not repaired. RFC 8415 specifies length-delimited status text without a terminating NUL; the empty/ASCII ABC witnesses follow that format. [RFC 8415 section 21.13](https://www.rfc-editor.org/rfc/rfc8415.html#section-21.13). Arbitrary-byte/embedded-NUL regression cases are not all protocol-conforming.

Fix record: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-status-logging/fixes/dhcpv6-status-message/finding.json`; patch SHA `3b0486de4b6708a75c361a042df76bc992f4bde4cd6b42294de80fb8818e375e`.

## Formal scope and results

Callee-first current C/H contracts were resolved before generation. The candidate guards length readability/initialization, accepted payload storage/initialization and prefix bounds; rejected lengths retain unused payload/code and arbitrary levels. It requires no NUL terminator. Accepted logging frames, dependencies and termination remain open. Fresh final Eva→WP and independent WP use the same fixed implementation/candidate snapshot. Original assessment is historical and never promoted to repaired closure.

| Attempt | Valid/exported | Exit |
| --- | --- | --- |
| formal/assess-wp / helper-noRTOS | 2/2 | 0 |
| formal/assess-wp / helper-endian | 2/2 | 0 |
| formal/assess-wp / target-original | No complete nonempty export | -9 |
| formal/assess-wp / target-entry | No complete nonempty export | -9 |
| formal/assess-wp / false-target | 0/5 | 0 |
| formal/assess-wp / missing | 18/37 | 0 |
| formal/assess-wp / false-post | 5/7 | 0 |
| formal/assess-wp / proofNoRtos-modular | 2/2 | 0 |
| formal/assess-wp / proofEndian-modular | 3/3 | 0 |
| formal/assess-wp / proofRejected-modular | 6/9 | 0 |
| formal/assess-wp / proofEmpty-modular | 10/17 | 0 |
| formal/assess-wp / proofBytes-modular | 11/19 | 0 |
| formal/assess-wp / proofOptions-modular | 8/15 | 0 |
| formal/assess-wp / proofNoRtos-combined | 168/168 | 0 |
| formal/assess-wp / proofEndian-combined | 170/170 | 0 |
| formal/assess-wp / proofRejected-combined | 10/11 | 0 |
| formal/assess-wp / proofEmpty-combined | 158/160 | 0 |
| formal/assess-wp / proofBytes-combined | 158/160 | 0 |
| formal/assess-wp / proofOptions-combined | 158/160 | 0 |
| formal/final-wp / dhcpv6DumpStatusCodeOption-independent | No complete nonempty export | -9 |
| formal/final-wp / proofRejected-combined | 10/11 | 0 |
| formal/final-wp / proofEmpty-combined | 158/160 | 0 |
| formal/final-wp / proofBytes-combined | 158/160 | 0 |
| formal/final-wp / proofOptions-combined | 158/160 | 0 |

Totals: `{"phases": 9, "argv": 110, "complete_wp": 21, "incomplete_wp": 3, "completed_eva": 10, "failed_eva": 0, "csv_files": 31, "csv_rows": 58219}`. Raw logs, all actual argv, four-field unique goal identities and every literal seven-column CSV row (including multiline continuations/duplicates) are in the validation artifacts. Missing, timed-out, empty or failed exports are nonpositive.

## Remaining final obligations

The final independent target attempt timed out without an export. Completed context attempts retain these unresolved goals:

- `typed_dhcpv6DumpStatusCodeOption_loop_variant_decrease_part1` (`dhcpv6DumpStatusCodeOption`, property `dhcpv6DumpStatusCodeOption_loop_variant`).
- `typed_dhcpv6DumpStatusCodeOption_loop_variant_decrease_part2` (`dhcpv6DumpStatusCodeOption`, property `dhcpv6DumpStatusCodeOption_loop_variant`).
- `typed_proofRejected_exits` (`proofRejected`, property `proofRejected_exits`).

These are the exported residue for those contexts. They do not inventory the missing general-target export or remove its model and callback gaps.

## Qualifications

- Both original native witnesses use valid initialized length-delimited payloads and no callbacks. Their first reported fault is in the actual formatted-string library checker, with the exact unchanged target callsite retained; reported READ width/address is not a hardware load-start claim.

- The original ordinary-output fixture failed because its expected string omitted actual indentation. That exact failure is retained; a fresh fixture changing only two literal prefixes passed on the same original body. No failed oracle is relabeled passing.

- The private implementation repair caches validated message extent and logs a bounded character sequence, stopping at NUL. It changes backend call/lock frequency. Arbitrary callbacks may still free/mutate the input or change streams; no lifetime, reentrancy, frame, output-success or termination bridge is claimed.

- RFC 8415 section 21.13 defines a length-delimited UTF-8 message and forbids a terminating NUL. Empty/ASCII ABC witnesses satisfy that format; arbitrary-byte/embedded-NUL matrix cases preserve implementation behavior without all being protocol-conforming. Historical normative reference: https://www.rfc-editor.org/rfc/rfc8415.html#section-21.13.

- Entry payload storage/initialization is conservative; legitimate callbacks that initialize bytes later are outside that candidate. Rejected lengths 0/1 preserve unused payload/code and arbitrary levels. No NUL precondition masks the repaired empty/nonterminated cases.

- Accepted-path assigns, From effects and termination remain open. The conditional termination requirement covers rejected lengths only. The rejected From clause has a finite Eva indirect-dependency Unknown. Symbolic endian postcondition/assertion Unknowns remain distinct from independent helper WP.

- Whole-TU native PRIuSIZE/%u versus size_t diagnostics remain unchanged. Formal whole-TU parsing inserts unsigned-int casts at Options/Auth. Ordinary dispatcher formal evidence is translated-call diagnostic, and no whole dispatcher native execution is claimed.

- The proofNoRtos/proofEndian combined states never enter StatusCode/Options. Their green target rows are vacuous/unreached diagnostics, not target or ordinary-caller coverage. All Dead/unreachable rows remain literal in the CSV artifacts.

- Actual helper bodies are present for Eva/From; WP is modular and independently rechecks selected noRTOS/endian bodies. Installed Typed/stdio/variadic models and any stronger, skipped, translation or timeout warnings remain assumptions/gaps. No prior open provider is accepted.

- Automatic diagnostic baseline has empty SDK fingerprint. Every separate setup, native, assessment and final phase has 751 installed-share files and 32,376 SDK files before/after capture. Native phases additionally capture actual linked library hashes; this is not a whole-host or library-source freeze. Inherited no_retroactive_primary_or_parse_capture schema wording does not deny those contemporaneous captures.

- The frozen catalog contains a stale default consumer hint for supporting caller DumpOptions. The final source-audited reverse consumer graph corrects it, without changing frozen contracts, bodies or analysis. This is a private metadata error, not a production defect.

- Private canonical candidates, matched C/H/private views, effective parsed specs and consumer scan are supplied; project-wide publication/invalidation and stale-header/drop-contract infrastructure remain root-owned gaps. Historical source proofs do not certify the repaired implementation.

- Native 784 cases/9409 checks and real /dev/full observations are finite regressions, not universal proofs. A source argument addresses 16-bit-int precision without claiming that ABI was executed. Main implementation integration remains separate from this private repaired view.

## Replay and preservation

`/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-status-logging-final-selected/validate_replay.py` accepts explicit fresh baseline/phase/SDK/output paths and performs read-only validation. The recorded source-bound command plans and before/after manifests are retained. The final audit checks 42 earlier seals, actual dependency headers, effective contracts, private patch application and the first 31 policy plus 15 feature tests. Those tool tests supplement native regressions; they do not prove the implementation.
