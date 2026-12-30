# Parallel NTP extension lookup and trace dumping

The coordinator replayed `ntpGetExtension` and `ntpDumpExtensions` with actual helper bodies, separate input scopes and native comparisons. Both targets remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below. Scoped counts are not additive coverage of the general APIs.

The short scopes allow NULL/unused storage when length is below four bytes. The first-invalid scopes require only the reached object pointer and readable initialized length field, whose encoded value is below four or above the declared length; unused type, payload and tail bytes remain unconstrained. The general getter uses an inductive reached-offset relation for guarded length/type initialization and returns an alias into its input. Its termination condition `length <= SIZE_MAX-UINT16_MAX` is not an input restriction. General body/caller obligations remain open, and no full NULL-search completeness theorem is proposed.

Worker schedules were getter short 50/50, first-invalid 44/50, general 42/54; dump short 37/37, first-invalid 30/37, original general dump 11/15. Actual swapInt16 was 2/2 and parameter-name lookup 24/26. Empty configured OS helper bodies exported zero goals, supplying no independent certificate. Trace-chain and actual packet-caller attempts timed out without JSON. Typed packed-memory, skipped alignment/function-pointer checks and Why3 translation failures remain explicit; neither failures nor native success are treated as proofs.

The source guard in the trace-enabled extension loop tests total length instead of remaining length. A four-byte first extension followed by a one-, two- or three-byte tail leads to a later length-word access outside the supplied extent. Actual native ASan witnesses retain an earlier format mismatch: `PRIu8` receives size_t, with native x86_64 `%u` expecting unsigned int but receiving unsigned long. Consequently the witnesses are ABI-qualified observations, not portable defined-prefix proofs. The original packet fixture uses poll=0 and does not settle unrelated packet shift behavior.

Strict debug builds retain that format failure. Diagnostic executable builds demote format warnings explicitly; production code and tracing are unchanged. Frama-C x86_64 and x86_32 use `%hhu` and insert `(int)length`, so the 32-bit model run does not repair the native format issue. No native32 execution is claimed. Finite Eva reaches an invalid memory assertion and stops propagation; the merged source row is Unknown, not an Invalid proof row. Dead successors and non-returning analysis summaries are not successful coverage or infinite-loop evidence.

Four clean finite short/first-invalid contexts provide two target and two endian-helper From clauses. Three general contexts provide three target and three helper clauses conditionally on unresolved quantified initialization/invariant obligations. Corrected candidate03 adds the missing indirect byte dependency from candidate02; the negative direct-byte omission remains Unknown. False-post, violated-requirement and fault-pruned contexts are excluded from positive counts. Actual NTS caller code is loaded only to check functional parser call requirements; it supplies no cryptographic implementation/security proof and retains its open getter requirements. Existing helper specifications and standard libc assumptions are explicit; no successful substitute provider is used.

Each of six original/candidate native views performs 88,770 getter/oracle checks, 12 ABI-qualified trace cases and four ASan boundary observations. These samples include cases outside the narrowed annotation domains. All 44 view C/H identities, 20 formal preprocessing comparisons, 36 native comparisons including six self-comparisons, and re-enumerated native header dependencies are checked. Common and debug translation units retain their distinct measured profiles. Thirty of 36 strict native TU/caller builds pass; all six debug builds retain the original format error. Actual endian, trace, string, OS and libc bodies execute; structural AEAD-format logging performs no cryptographic processing.

The coordinator checks sealed assets, source/header and baseline identities, actual commands, unique nonempty schedules and Valid verdicts, negative controls and frozen inputs. Four historical SNTP snapshot annotation differences are retained separately; captured original NTP and explicit helper dependencies match the coordinator. All 751 installed share files and selected executable resolutions are stable; native dependency paths are re-enumerated. This is not a full OS/runtime-library image. All 31 policy and 15 feature tests pass after import; production C/H remain unchanged.

See the [worker handoff](parallel-ntp-extensions/WORKER_HANDOFF.md), [coordinator audit](parallel-ntp-extensions/coordinator-review.json) and [machine record](parallel-ntp-extensions-results.json). Replay `candidate03-assets/replay.py`, then `native03-assets/replay_native.py`, with a fresh matching baseline and fresh outputs, wrapping both in `model_freeze_all.py`. The supplied historical `seal04.py` references worker history and must not be used as a portable coordinator recorder. The copied bytecode artifacts remain immutable evidence; both replay drivers disable bytecode writes.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| independent-get-short | 50/50 | 18/18 |
| independent-get-first | 44/50 | 14/18 |
| independent-get-general | 42/54 | 13/18 |
| independent-dump-short | 37/37 | 13/13 |
| independent-dump-first | 30/37 | 11/13 |
| helper-swapInt16 | 2/2 | 0/0 |
| helper-ntpGetParamName | 24/26 | 11/11 |
| helper-os-locks | Empty diagnostic; no certificate | Unavailable |
| false-get-short-posts | 0/1 | 0/0 |
| false-get-first-posts | 0/1 | 0/0 |
| false-dump-short-posts | 0/1 | 0/0 |
| false-dump-first-posts | 0/1 | 0/0 |
| caller-getShort | 4/4 | 0/0 |
| caller-getFirstInvalid | 6/10 | 1/2 |
| caller-getFoundSparse | 6/11 | 2/4 |
| caller-getTailSparse | 6/11 | 2/4 |
| caller-getOffsetChoice | 14/24 | 9/16 |
| caller-dumpShort | 3/3 | 0/0 |
| caller-dumpFirstInvalid | 5/9 | 1/2 |
| caller-getBadShort | 3/5 | 1/2 |
| caller-getBadFirst | 6/11 | 2/4 |
| caller-dumpBadShort | 3/5 | 1/2 |
| caller-dumpBadFirst | 6/11 | 2/4 |
| actual-nts-parser-call-requirements | 6/27 | 0/0 |
| general-dump | 11/15 | 9/13 |
| actual-trace-chain | No JSON; announced 101 | Unavailable |
| affected-caller-dump-short | No JSON; announced 110 | Unavailable |
| affected-caller-dump-first | No JSON; announced 114 | Unavailable |

Each short, first-invalid and general scope remains separate. Empty helper schedules and missing reports supply no independent certificate.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
