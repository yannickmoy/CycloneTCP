# SNTP/NTP/DNS/mDNS lane repair cutoff

This audit covers the confirmed implementation findings in the lane's immutable handoffs through UDP allocation and the coordinator's explicitly assigned encoded-name comparison follow-up. It does not claim that every remaining function has been examined.

Applied repairs are recorded independently of proof progress:

| Finding family | Dedicated record |
| --- | --- |
| NTP extension remaining extent and overflowing end arithmetic | `fixes/ntp-dns-bounds/README.md` |
| NTP extension size-format mismatch | `fixes/ntp-dns-bounds/README.md` |
| NTP packet out-of-range poll shift | `fixes/ntp-dns-bounds/README.md` |
| DNS SRV dump reached-field width | `fixes/ntp-dns-bounds/README.md` |
| DNS-SD SRV comparison short-prefix width | `fixes/ntp-dns-bounds/README.md` |
| mDNS/DNS-SD conflict-name conversion, actual capacity and no-progress behavior | `fixes/mdns-name-conflicts/README.md` |
| UDP/IP/Ethernet/PPP payload-plus-header wrap | `fixes/udp-ip-link-allocation/README.md` |
| Encoded DNS compression/end ordering and binary-label equality | `fixes/dns-encoded-compare/README.md` |

Remaining observations are deliberately not mislabeled as confirmed ordinary-input failures:

- Unchecked zero-length encoding of malformed names in SendProbe and some formatters is retained in `HANDOFF_MDNS_SEND_PROBE.md`. The bounded native malformed-name outputs are real observations, but whether these direct helper inputs are accepted API states and which error behavior is required still needs review. No silent protocol-policy change is included here.
- Ignored UDP errors, repeated-address records, per-update clock reads and unsigned TTL multiplication are retained functional observations. Their intended policy must be decided before calling them necessary code repairs.
- The configured stdio backing-buffer alias, encoder source/destination overlap, record/output pointer casts and freed-context/pending-message observations keep their original ABI, separation and ownership/lifetime qualifications. They do not establish that ordinary live callers violate their requirements.
- Parser/packed/Typed initialization gaps, unknown From clauses, unsupported RTE categories, timeout/missing reports, alternate-profile annotation parse failures and unproved callees are proof/tool limitations, not automatically production defects.

The shared LEANin delivery guidance now points to dedicated finding reconciliation; the coordinator owns that shared documentation and index. No shared skill, registry, policy, installed model or integrity tool was edited by this lane. All prior seals and failed attempts remain intact. None of the native regression counts is a replacement for a new source-bound formal proof after these production changes.
