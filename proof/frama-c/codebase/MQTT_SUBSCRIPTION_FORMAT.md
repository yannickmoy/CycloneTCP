# MQTT subscription formatting

The small-buffer and long-topic error scopes are proved. General successful formatting remains **unreviewed**, with copy, packed-header and dependency obligations open. Production C/H, the target registry and installed models are unchanged.

| Scope | SUBSCRIBE independent | UNSUBSCRIBE independent | Caller replay |
| --- | ---: | ---: | ---: |
| First serializer overflows: buffer sizes 1 and 6 respectively | 130/130, including 52 RTE | 118/118, including 49 RTE | 6/6 each |
| Default buffer, topic length greater than 1015 | 266/266, including 144 RTE | 240/240, including 127 RTE | 4/4 each |
| General default-buffer formatting with actual helpers | 600-second wall timeout, no complete report | 289/329, including 114/127 RTE | 12/13 each |

Later copy/header checks in the error scopes are unreachable. Their success does not prove those paths for successful packets. All attempts, including earlier timeouts and unresolved arithmetic variants, remain in the [evidence record](mqtt-subscription-format-results.json).

## Proved error scopes

The small-buffer contract requires only a writable initialized packet identifier and an object pointer for `buffer[0]`. It permits a null topic and arbitrary QoS because the topic is never read. The identifier advances first, with 65535 rolling over to 1; the short serializer then returns overflow without writing the buffer or output metadata. Each caller replay validates 16 preconditions, 24 assertions and both dependency clauses. The identifier is a direct arithmetic input and an indirect branch-control input; adding the latter dependency resolved the initial From gap.

The default-buffer long-topic contract has nine requirements. In addition to identifier and buffer-prefix access, it requires a readable initialized string, length at most `SIZE_MAX-9`, length greater than 1015, and separation of the topic from the identifier and buffer bytes 5–6. These separations preserve the topic until `strlen` runs. Only the identifier and those two buffer bytes are written; packet pointer and length remain untouched, including when initially uninitialized.

Five checked local assertions expose identifier rollover, the written prefix, initialization, stable topic length and the overflowing string-write extent. The final contract states separately that the identifier advances correctly and that bytes 5–6 encode the resulting identifier. Together these determine the exact wire result. Earlier formulations that distributed bit masks through an entry-state conditional retained one open arithmetic/wire obligation; focused SMT, mask/shift tactics and hypothesis filtering did not close it. No assumption or executable change was added to replace that obligation.

The long-topic caller replays validate all 54 preconditions and 24 assertions per function. Two dependencies validate; the constant-return `from nothing` clause remains Unknown. The original, larger long-topic contracts also had successful caller replays, but their independent runs timed out; they are not substituted for the final complete schedules.

## General formatting remains open

The general candidate has 14 requirements for SUBSCRIBE and 13 for UNSUBSCRIBE. Writability is conditional on which serializers fit. Source data must be separate from the copied destination, while overlap involving the terminating byte and safe header-source aliases remains permitted. These are sufficient proof scopes, not weakest API contracts.

Both functions advance the identifier and write it at bytes 5–6. Topics longer than 1015 overflow before string writes. SUBSCRIBE with length 1015 writes the string and then fails on the QoS byte, preserving packet pointer and length. Successful lengths are at most 1014 for SUBSCRIBE and 1015 for UNSUBSCRIBE.

The payload specification respects write order: a topic byte located at buffer position 7 or 8 is copied after that position has been overwritten by the string-length prefix. The header is written after the payload copy. A separate dependency refinement adds topic bytes as a direct input to the returned packet pointer, whose offset depends on header width. That corrected clause still remains Unknown. General caller replays validate all 322/299 preconditions and 83 assertions per function; the remaining caller WP obligation is the quantified payload postcondition. Target From results are 10 Valid/7 Unknown and 5 Valid/6 Unknown.

The actual helper views remove Short, String, Byte and Header contracts at declarations and definitions and inline their original bodies. The header loop uses a ghost capture of its initial remaining length and seven checked invariant candidates. Several invariant-preservation and memory obligations remain open in the general scope. The modular SUBSCRIBE attempt is 174/195 and assumes unreviewed helper contracts. None of these results establishes general formatting correctness.

## Independent checks and replay

Native checks pass **15,494,528 calls** across buffer sizes 1, 6, 7, 9, 10 and 1024, plus **132 separately classified metadata-alias cases**. They exercise all 16-bit identifiers, length boundaries, wide QoS values, partial initialization, null topics where unread, and safe ordered aliases. The oracle computes string length after identifier writes and snapshots copied source bytes after the string-length writes. Original C, ASan/UBSan and exact initialized-frame checks are used; groups overlap and are not unique-input counts.

Actual-body Eva fixtures validate **95 assertions per function**, without assuming target contracts. These include safe buffer aliases and platform-specific metadata aliases. For example, on the pinned little-endian profile, advancing identifier 255 to 256 changes a topic pointing into that identifier from length 1 to 0. Such metadata aliases are outside the stable-topic candidate and are not portable ISO C proof claims.

Ten strict caller compilations, fourteen negative WP controls, eight positive guards and two negative alias Eva controls pass. False identifier/payload claims are rejected; changing buffer size or removing a relevant separation/length guard invalidates the corresponding exclusion claim. Parsed-body, executable-token, same-profile preprocessing and frozen-input audits pass. The joint validation run passes all 31 policy and 15 feature tests.

The maintained `verify_mqtt_subscription_*.py` drivers accept `--help`; replay into fresh output directories. The evidence JSON contains complete schedules, failed goal identifiers, patch hashes, model assumptions and historical attempts. Results are relative to the pinned Typed and local string models, not a certificate for other feature configurations or native libc implementations.
