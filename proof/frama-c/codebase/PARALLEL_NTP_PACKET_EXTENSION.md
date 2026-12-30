# Parallel NTP packet and single-extension trace investigation

The coordinator replayed `ntpDumpPacket` and `ntpDumpExtension` using private annotation views and actual helper/caller bodies. Both remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below; distinct scopes are not additive coverage.

The short packet scope requires length<48 and the short extension scope length<4. Both permit unused NULL/storage and claim no logging or writes. Worker independent schedules were 235/235 (72 runtime checks) and 51/51 (8 runtime checks). These narrowed contracts cannot be installed on ordinary callers: reached extension-loop calls already have n>=4. The packet header proposal restricts length<52 and entry poll to the unsigned-int shift width, with only reached fields initialized. It supplies no bounded frame/termination guarantee and is insufficient to preserve reread fields through stream-buffer aliases. The extension field proposal guards type/payload/AEAD structural fields by actual branches, leaves encoded length unused, and retains malformed exits without unnecessary whole-object initialization. It supplies no general portable defined-execution guarantee once the existing format mismatch is reached.

Worker extension-field WP was 11/20 versus original8/19; packet-header, general packet and actual helper-chain attempts timed out without JSON. Endian helpers closed4 goals; parameter-name24/26, timestamp2/8 and array7/16 retained gaps. Empty OS schedules supply no certificate. Eight local flexible-array WP fixtures failed model generation without schedules; actual byte-storage callers are separate evidence. Typed packed-pointer and unsupported alignment/function-pointer checks remain explicit. Actual SNTP/NTS audits check functional call requirements only, with open ordinary caller requirements; no cryptographic processing or security proof is claimed.

The original packet expression shifts by poll: 0..31 are defined for the measured32-bit unsigned int, while32/255 trigger UBSan before extension formatting. The actual response caller reaches this trace before its version-zero rejection in the explicit auxiliary SNTP profile; its self-aliased zero-length IP comparison fixture remains qualified, with no external reachability claim. A separate actual-libc setvbuf observation starts with poll0 and rereads76 after logging in shared calloc512 storage; ordinary and separate-buffer controls return. This is a configured libc observation, not a portable fixed-clobber theorem. Separation from FILE alone does not establish separation from its backing buffer.

The existing native extension format mismatch passes size_t unsigned long to PRIu8/%u expecting unsigned int. Frama-C expands %hhu and inserts `(int)length`; this model transformation does not repair original C. Native extension results retain this ABI qualification. Thirty of35 strict TU builds pass; all five debug builds retain the format error, explicitly demoted only for diagnostic executable builds alongside unused-parameter warnings. No production fix or native32 result is claimed.

Each of five native views performs113 direct packet calls,4 short-extension calls,41 ABI-qualified extension cases,3 early response calls and64 actual response calls, plus four shift-abort controls. The output audit checks65 packet,41 extension and64 response records per view against expected and original output. These finite samples extend beyond narrowed annotation domains and do not prove their call preconditions. All21 generated C/H token identities,12 formal preprocessing comparisons and35 native comparisons including seven self-comparisons match. Actual endian/trace/OS/IP and original SNTP bodies execute; no successful provider is substituted.

From evidence has zero target clauses: four helper clauses in packet-header contexts, ten in transformed-stdio extension contexts, and four in actual packet-caller contexts. The ten transformed-stdio clauses are not positive validation of defined original-native-C executions. Short contexts emit no From clause. Fault-pruned, false and invalid contexts are excluded from positive coverage; helper specifications and standard libc assumptions remain explicit.

All four coordinator phases freeze source, transitive headers, configurations, scripts, executable resolutions and751 installed share files. Native headers are re-enumerated. Captured original SNTP C/H match the coordinator; worker-root historical annotation metadata differs, with identical executable tokens. The formal replay adapter captures the actual shared baseline selection instead of assuming the worker's directory layout; underlying proof/native argv and limits are unchanged. Earlier native02's wrong expected abort status remains archived; corrected native03 reruns with explicit sanitizer options. Tests pass31 policy and15 feature cases after import; production C/H stay unchanged.

See the [worker handoff](parallel-ntp-packet-extension/WORKER_HANDOFF.md), [coordinator audit](parallel-ntp-packet-extension/coordinator-review.json) and [machine record](parallel-ntp-packet-extension-results.json). Replay the supplied coordinator formal adapter, caller, native and alias drivers in fresh outputs with matching baseline profiles and `model_freeze_all.py`; run the native output audit and read-only summary adapter afterward. Historical `seal.py` and `qualify_from.py` depend on worker history and must not be used as portable coordinator recorders.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-packet-short | 235/235 | 72/72 |
| formal/independent-extension-short | 51/51 | 8/8 |
| formal/independent-packet-header | No JSON; announced 110 | Unavailable |
| formal/independent-extension-general | 11/20 | 5/8 |
| formal/helper-endian | 4/4 | 0/0 |
| formal/helper-param-name | 24/26 | 11/11 |
| formal/helper-timestamp | 2/8 | 0/4 |
| formal/helper-array | 7/16 | 5/9 |
| formal/helper-empty-locks | Empty diagnostic; no certificate | Unavailable |
| formal/false-packet-short-posts | 0/1 | 0/0 |
| formal/false-extension-short-posts | 0/1 | 0/0 |
| formal/caller-packet-short-packetShort | 3/3 | 0/0 |
| formal/caller-extension-short-extensionShort | 3/3 | 0/0 |
| formal/caller-packet-header-packetBadHeaderExtent | 1/21 | 0/0 |
| formal/caller-extension-short-extensionBadShort | 2/3 | 0/0 |
| formal/caller-false-packet-short-packetShort | 3/3 | 0/0 |
| formal/caller-false-extension-short-extensionShort | 3/3 | 0/0 |
| formal/caller-extension-general-extensionPayloadSparse | 7/11 | 2/3 |
| formal/caller-extension-general-extensionAeadPayloadSparse | 4/15 | 4/7 |
| formal/caller-extension-general-extensionMissingPayload | 7/11 | 2/3 |
| formal/general-packet | No JSON; announced 109 | Unavailable |
| formal/general-extension | 8/19 | 3/8 |
| formal/packet-real-helper-chain | No JSON; announced 179 | Unavailable |
| formal/extension-real-helper-chain | No JSON; announced 85 | Unavailable |
| formal/affected-actual-caller-extension-short | 11/16 | 9/13 |
| formal/affected-actual-caller-extension-general | 11/21 | 9/13 |
| callers/requirements-sntp-packet-short | 3/14 | 0/0 |
| callers/requirements-sntp-packet-header | No JSON; announced 50 | Unavailable |
| callers/requirements-nts-packet-short | 9/21 | 0/0 |
| callers/requirements-nts-packet-header | No JSON; announced 57 | Unavailable |

Each short, header-field and extension-field scope remains separate. Empty helper schedules and missing reports supply no independent certificate.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
