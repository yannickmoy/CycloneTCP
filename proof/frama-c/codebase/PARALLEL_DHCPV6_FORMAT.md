# Parallel DHCPv6 formatter investigation

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

The coordinator reproduced dhcpv6AddOption at67/83 independent goals and dhcpv6AddSubOption at89/109, with actual swapInt16 at2/2. Both targets remain reviewed=false and uncertified. Candidate annotations stay in private proof views; no production implementation or public contract is installed.

| Target | Independent | RTE |
| --- | ---: | ---: |
| dhcpv6AddOption | 67/83 | 12/17 |
| dhcpv6AddSubOption | 89/109 | 14/21 |
| Actual swapInt16 | 2/2 | No nontrivial generated RTE goals |

The guarded contracts preserve the implementation's NULL/error/append order. AddOption accepts NULL message or NULL count without requiring storage for unused arguments. SubOption only checks its base pointer: nonnull base makes a readable initialized count mandatory, so NULL count lies outside that domain. Early errors do not demand writable counts, readable unused payloads or writable output arrays. The explicit nonwrapping bound applies only when the capacity addition is reached; it excludes a demonstrated implementation path rather than claiming the code validates it.

Append requires only the exact written tail, a writable count and the needed payload range. SubOption additionally needs a writable initialized base-length field. Count, written tail and base field are separated as specified; payload is separated from its memcpy destination, while header and base-field source aliases remain admitted. Entry initialization still restricts some source aliases whose bytes would be overwritten before copying. Tail-only validity leaves pointer-provenance and packed-access goals open.

SubOption's base-length postcondition deliberately models narrowing modulo65536. It does not impose a fictitious relationship between that field and the overall message count. Adequate backing storage can satisfy the theorem while those lengths describe an inconsistent protocol message; this is a memory/operation contract, not packet-consistency certification. A defined ACSL endian expression follows the actual _CPU_BIG_ENDIAN guard without an axiom or lemma, and the real cpu_endian.c helper is analyzed. Only the captured little-endian x86_64 profile is covered.

Unresolved target goals concern packed/byte access, initialized words, memcpy requirements, returned pointers, header postconditions and append frames. Typed and the unchanged local string/memcpy model remain explicit assumptions. No Bytes result is accepted, and no new From clause or From validation is claimed.

The modular NULL caller proves34/34. Success and field-narrowing callers prove16/38 and14/17; their assumptions include unproved formatter postconditions. The error caller times out at120 seconds after126 announced goals, with no JSON and no partial success count. Actual-body success Eva has39 Valid AddOption properties,45 Valid SubOption properties, one Valid endian-helper property and36 Valid caller properties. NULL/error contexts retain Unknown pointer comparisons/representation checks and Dead append paths. Separate large-backing field-narrowing context and public client/relay source audits do not establish all-caller or remote reachability.

Original and candidate native builds each pass350,081 actual calls under ASan/UBSan. Cases cover all16-bit codes, option lengths through65536, all base field lengths, a bounded count/length matrix, NULL/error precedence, read-only counts, unused pointer representatives, a nine-byte output allocation, source/base-field aliasing and full buffer frames. Source/header token streams and native preprocessing match; both enabled public client/relay translation units compile with strict pointer/prototype checks.

Separate actual-body controls reproduce four boundary behaviors:

- AddOption with count SIZE_MAX and zero payload wraps its capacity expression and writes two bytes starting one byte before a1232-byte allocation; ASan reports the write.
- SubOption with nonnull base and NULL count performs a null-pointer load detected by UBSan.
- SubOption with count SIZE_MAX can write an in-bounds header and wrap the count to3; this lies outside the nonwrapping requirement.
- SubOption with old base length65535, count8 and zero payload uses valid large backing storage, narrows the base field to3 and raises the count to12. This is admitted modular behavior, not a valid-packet guarantee.

No executable fix or network-triggered exploitability claim is made. Both false-post controls are exact0/1 schedules. Missing-requirement controls leave the intended count, initialization, capacity or payload obligations open. The earlier combined control aborted on an unsupported flexible-array instance before export; it is retained as a rejected diagnostic. The corrected byte-backed controls and all12 exported schedules are nonempty, exact and unique, with Valid verdicts on passed rows.

Coordinator profiles and captured originals match; all selected context rows and outcome counts reproduce the worker. Inner freezes include333 installed model/header/theory files; the outer wrapper includes402 model/tool inputs. Thirty-one policy and fifteen feature tests pass after import. [Worker handoff](parallel-dhcpv6-format/WORKER_HANDOFF.md) and [machine record](parallel-dhcpv6-format-results.json) retain complete failed goals, source/model hashes and prior-evidence preservation.

Replay from an isolated CycloneTCP root with sibling dependencies. Run run_baseline.py --out FRESH_BASELINE --assets ASSETS, then run_format.py --run FRESH_BASELINE --out FRESH_OUTPUT --assets ASSETS, using the maintained parallel-dhcpv6-format directory as ASSETS. The static original/view files are the inputs; replay does not regenerate them or edit production. Use model_freeze.py around each run for the broader installed-input bracket. Keep one Frama-C process and one prover job, with the recorded resource limits.
