# NTP logging and DNS SRV bounds repairs

Status: applied to production C, focused native regressions passed; no new formal certificate. No network reachability, delivery, authenticity or cryptographic claim. Original dirty-source bytes are preserved in `before/`, the change is in `changes.patch`, and `source-hashes.json` binds that step. The subsequent `mdns-name-conflicts` repair changes a different function in `dns_sd_responder_misc.c`; its before hash equals this repair's after hash.

## Changes and rationale

- **NTP-EXTENSION-REMAINING-LENGTH:** `ntpDumpExtensions` checked total packet length at every iteration. After a four-byte extension, tails of one to three bytes could still reach the next extension length read. Check `length - i` before reading the header and compare `n` with that remaining extent, avoiding addition overflow. Positive and malformed short exits are retained.
- **NTP-EXTENSION-SIZE-FORMAT:** Both extension length messages passed `size_t` to a `PRIu8` conversion. Use C99 `%zu`, matching the actual argument type, without changing global compiler macros or suppressing the repaired source's format warnings.
- **NTP-POLL-SHIFT:** `1U << poll` was undefined for wire values32..255 on the captured32-bit unsigned-int ABI. Cache the byte once, shift an explicit32-bit operand only for exponents below 32, and print larger exponents symbolically. Ordinary0..31 output remains numeric. This retains the existing unsigned wire-byte interpretation; changing the public field to a signed protocol exponent is outside this repair. Caching prevents a logging-side reread from invalidating the checked exponent; it does not prove arbitrary logging aliases safe.
- **DNS-SRV-DUMP-WIDTH:** A record with a readable advertised RDATA extent shorter than six fixed bytes reached priority/weight/port reads. Require the six fields' bytes plus a name/root-label byte and constrain target-name parsing to this record's RDATA end. Malformed records return 0.
- **DNS-SD-SRV-COMPARE-WIDTH:** The comparator read all16 bits of priority, then weight and port without guarding the reached widths. Compare those six network-order bytes incrementally. A differing available prefix still returns its lexical ordering, including one-, two-, four- and six-byte inputs; an equal exhausted prefix is shorter. Only a complete fixed prefix reaches target-name/message reads, whose bounds use the advertised RDATA extent. Class/type early exits retain their original ordering. Pointer subtraction still requires the record and message to belong to the same live object when that later path is reached.

## Evidence and regression

Historical worker evidence is immutable:

- `worker-sntp/HANDOFF_NTP_EXTENSIONS.md` and `result-ntp-extensions.json`: remaining-length and format findings. The old native tail witness passes through the old format mismatch; it is not a portable defined-prefix proof.
- `worker-sntp/HANDOFF_NTP_DEBUG_PACKET_EXTENSION.md`: poll shift, including actual SNTP caller propagation before version rejection.
- `worker-sntp/HANDOFF_MDNS_RECEIVE.md`: `DNS-SRV-DUMP-WIDTH` and `DNS-SD-SRV-COMPARE-WIDTH`, with actual caller/profile qualification and per-length sanitizer categories.

`test.py --out <fresh-directory>` compiles actual production/helper bodies with ASan+UBSan, real libc/endian/logging/name helpers, no successful replacement providers, C11, strict format/type warnings and explicit feature-enabled no-RTOS configuration. The recorded profile enables IPv4/IPv6, mDNS/DNS-SD and NTP/DNS debug logging; it does not lower tracing to avoid the faulty functions. Actual GCC-M dependencies and input hashes bracket execution. This is native compiler/ABI evidence, not exhaustive SDK capture or a formal all-path proof.

The repaired suite passes 381 checks: 65 extension lengths, all 256 poll bytes, nine SRV dump extents and 51 partial/full SRV comparisons. Four preserved baseline processes fail for extension-tail OOB, poll shift UB, short-SRV dump OOB and short-SRV comparison OOB. The old NTP TU's two strict format diagnostics are separately retained; baseline witness builds demote only those original errors. Repaired builds use `-Werror` without format suppression. Empty/short packet, exact fixed-prefix, lexical difference and valid full target cases remain covered.

Initial test setup failed before compiling because `os_port_config.h` was missing from the test include path; `test.prep01.py` and raw test01 preserve that failure. The completed test02 used a historical captured profile path. Final replay uses a repository-relative profile include; neither production nor installed configurations are edited. `validation.json` binds the final commands, outputs and raw locations. No repair is inferred from old proof counts.
