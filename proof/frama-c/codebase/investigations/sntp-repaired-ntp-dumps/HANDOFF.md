# Repaired NTP packet and extension dump investigation

Targets are `ntp/ntp_debug.c:ntpDumpExtensions:1` and `ntpDumpPacket:1`. This is functional formatting, memory, frame and caller verification. Structural length and byte-dump helpers execute no cryptographic operation. Existing repaired implementation bytes are preserved; no new production repair is proposed by this batch.

The source is a fresh current-main snapshot, not an old saved state. Snapshot01 preserved contents but collapsed compatibility-symlink path identities; no analysis used it. Snapshot02 captures all 11,736 existing tracked paths plus the bound baseline inputs. Both original diagnostic baseline targets timed out at 15 seconds; those are profile-generation diagnostics, not proofs.

The measured profile has NTP trace level DEBUG, IPv4/IPv6 and SNTP enabled, and actual no-RTOS scheduler bodies. SNTP trace is absent/default-disabled, not an explicit zero definition. Packed header/extension sizes are 48/4 bytes, size_t is 64 bits, unsigned char is eight bits, and the captured native profile is little-endian. General alternate ABI/feature behavior is not established.

The repaired extension loop checks the remaining length before forming each extension pointer and reading its length. It rejects encoded lengths below four or above the remainder before printing and advancing. The Packet body caches the uint8 poll exponent, guards the uint32 shift below 32, and prints larger exponents symbolically. The extension printer uses `%zu` for its size_t argument. These source facts do not substitute for unproved loop, runtime, helper or frame obligations.

The Extension candidate requires only the reached pointer property and first length-field readability/initialization once at least four bytes are supplied. Short NULL inputs and first-malformed prefixes leave unrelated fields unused. Its active behavior deliberately does not pretend that the remaining chain's storage, initialization or logging effects have been discharged. The Packet candidate keeps all short-input storage unused. Revision1 used whole-header validity/initialization and encountered a WP duplicate IsInit-symbol failure involving its flexible array. Revision2 prepared a single bounded comparison using the actually read 48-byte header extent, but no substantive analysis used it. That expression change is not asserted to prove equivalence of pointer/type predicates. Appended storage, logging preservation and ordinary caller lifetime remain open.

Both target interfaces are imported into disposable original-body views. Only their old C/H function annotations are removed in those views; all helper contracts, loop annotations, executable tokens, original libc/model paths and enabled source branches remain. Public main sources/catalog are not edited. Normalized C is used for consumption comparison, not as the analyzed executable source. Reference/bare/imported bodies match exactly. A declaration-bound NtpExtension typedef comparison handles the generated anonymous-struct spelling only in comparison text; six negative controls reject missing/changed/colliding witnesses or changed clauses. It does not rewrite an imported clause or infer unrestricted type equivalence.

Twelve actual helpers are scheduled independently before finite Eva/From assessment, selected behaviors, combined modes and fresh independent targets/callers. Real no-RTOS empty functions can export zero goals; those are nonpositive diagnostics. Standard libc contracts and Frama-C variadic transformations remain assumptions/limitations. Packed casts, union predicates, flexible-array initialization and missing logger frame specifications remain explicit boundaries. General `sntpClientCheckResponse` and `sntpClientSendRequest` obligations are separate from finite short/version-error caller contexts. NTS caller locations are source-inventory observations only; their cryptographic chains are outside this task.

Native preparation initially stopped at a fixture header-order conflict between unistd declarations and no-RTOS sleep macros, before any linking/program execution. Its raw failure is preserved. The corrected fixture changes include order only; 18 successful nonfixture preparation commands are explicitly reused, with 94 fresh commands completing the 112-command logical preparation. There are 28 actual dependency sets and 14 original/candidate preprocessing comparisons. A later plan-only arithmetic assertion incorrectly expected 120 commands; the actual execution plan has 124. That producer failure preceded any native execution and is separately recorded, without a reconstructed capture claim.

Native execution uses six actual source units plus the fixture and real libc. There are no wrapped or substituted providers. Unused sections are discarded by the linker, so general networking is not closed. Original/candidate plain/sanitized programs compare full formatted output against a byte-oriented oracle, check input frames, readonly storage, short/malformed/trailing extensions, all 256 poll values and three actual SNTP caller paths. Stderr redirection and byte-backed/packed access remain measured compiler/ABI observations. Native poison is not formal uninitialized-storage evidence. False-observer and invalid-memory controls are distinguished; no invalid-memory control becomes a necessary production fix without an ordinary valid-input path.

Full installed runtime captures include Frama/Opam libraries and plugins, Why3/Qed, all three shares, compiler children/startfiles, Python runtime, resolved ELF dependencies and native SDK headers. Actual GCC-M dependencies and linked-binary ldd paths are checked against contemporaneous manifests. Earlier source-bound evidence is not retroactively extended. Failed setup captures and incomplete/empty reports remain preserved.

Retained formal01 has 64 stages: 34 actual-body Eva/From, 17 completed nonempty WP exports, two empty WP exports, one 90-second timeout and nine failed WP exports, plus the zero-goal consumption parse. The general Extension export is28/48 with10/14RTE. The general Packet and both ordinary caller schedules are model failures, not zero-goal successes. Eight failed schedules have the duplicate IsInit model error; the falseFirstInvalid WP control instead reports undefined array size. Selected early Extension behaviors8/14 have zero RTE and do not close helpers, loop frames or the general function. Final per-schedule data below is not aggregated into a proof.

Revision2 zero-goal preparation succeeded, but its fixed schedule stopped at its first command because the map supplied a nonexistent Why3 config path under the profile subdirectory. The existing config is at baseline01/run/why3.conf. Exactly one zero-goal stage failed; no revision2 WP/Eva schedule executed. All captures closed unchanged. With integration taking priority, this pending refinement is preserved untested rather than retried. Revision1 remains the retained candidate; neither revision is accepted.

Native124 commands completed with four365-case programs,20 controls and28 actual-M sets. The first-fault controls report NULL extension/header member access; READ2 atoffset2 beyond a1-byte allocation; READ1 atoffset1 beyond a1-byte header; appended-extension READ2 atoffset50 beyond48bytes; and freed-extension READ2 atoffset2 within a freed4-byte object. The last case is temporally invalid despite spatially fitting. Eight deliberately false observer assertions abort. Null-member diagnostics provide no access width, and none is inferred. Exact original/candidate source lines/hashes, addresses and geometry are preserved by native-audit03.

The first read-only validator conservatively missed the false CSV rows because Frama omits the label and prints literal backslash-false. The preserved reader/result is corrected with exact function/source/line binding and the actual named alarm. A blank Packet-short end-state remains unrecognized as positive non-bottom evidence; native and raw alarm observations stay separate. All seven CSV fields and duplicate multiplicity are retained. Captured policy/feature test outcomes are recorded at publication. Worker self-review only; reviewed/accepted/certified remain false.


| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osSuspendAllTasks | None/None | None/None | False |
| wp-osResumeAllTasks | None/None | None/None | False |
| wp-swapInt16 | 2/2 | 0/0 | True |
| wp-swapInt32 | 2/2 | 0/0 | True |
| wp-ntpGetParamName | 25/26 | 11/11 | True |
| wp-debugDisplayArray | 7/16 | 5/9 | True |
| wp-ntpDumpTimestamp | 2/8 | 0/4 | True |
| wp-ntpDumpNtsAeadExtension | 9/21 | 7/15 | True |
| wp-ntpDumpExtension | None/None | None/None | False |
| wp-ipIsMulticastAddr | 12/12 | 9/9 | True |
| wp-ipIsBroadcastAddr | 7/7 | 5/5 | True |
| wp-ipCompAddr | 31/35 | 19/19 | True |
| wp-short-extensions | 8/14 | 0/0 | True |
| wp-first-invalid | 8/14 | 0/0 | True |
| wp-short-packet | None/None | None/None | False |
| combined-extensionsThree | 18/34 | 0/0 | True |
| combined-firstThree | 18/34 | 0/0 | True |
| combined-trailingOne | 18/34 | 0/0 | True |
| combined-packetShort | None/None | None/None | False |
| combined-packetPoll31 | None/None | None/None | False |
| combined-callerVersionZero | None/None | None/None | False |
| wp-ntpDumpExtensions | 28/48 | 10/14 | True |
| wp-ntpDumpPacket | None/None | None/None | False |
| wp-sntpClientCheckResponse | None/None | None/None | False |
| wp-sntpClientSendRequest | None/None | None/None | False |
| wp-falseShortExtensions | 5/6 | 0/0 | True |
| wp-falseFirstInvalid | None/None | None/None | False |
| wp-falseShortPacket | None/None | None/None | False |
| wp-falseActivePacket | 1/5 | 0/0 | True |

Schedules overlap and are not added into a certificate. The initial candidate remains the retained source-bound attempt; untested revision2 is separate; full four-part goal keys, strict passed verdicts, seven-field literal CSV and all failed/empty exports remain external.

Native: 4 original/candidate plain/sanitized programs, [365, 365, 365, 365] finite cases, 20 negative executions, 124 commands, 28 actual dependency sets. Exact control categories, first frames/source hashes, printed widths and numerical allocation geometry are in native-audit03/result.json. No missing access width is inferred.

Evidence: /home/moy/framac-proof-evidence/ntp-utilities-20261230/repaired-dumps
Result SHA256: 80ca9371693c8b16e5c227c7f6840a5de8a9aceccef8a5d3fc22c146ce36b2fe
Assets: 79; raw files: 37242; closed stable captures: 21; prior anchors: 113. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
