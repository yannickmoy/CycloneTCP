# Implementation fixes

The user authorized direct implementation repairs in CycloneTCP and its local
dependencies on 2026-12-28. This directory records changes, rationale, original
source/evidence, regression commands and remaining proof obligations. It is separate
from `proof/frama-c/bugs/`, which contains analyzer/model issues.

Audit scope: known findings in the existing codebase reports, core findings and
the three investigator handoffs, reconciled on2026-12-28. This is not a claim that
all unproved functions have been examined. The retained keyword candidate inventory
is a search aid, not a list of177 confirmed bugs. Model gaps, failed fixtures and
out-of-contract calls are classified separately below.

## Direct repairs from this reconciliation

| Record | Changes and validation |
| --- | --- |
| [Coordinator repairs](coordinator-20261228/README.md) | Three Modbus guarded reads; MQTT identifier/capacity/PUBLISH; MQTT-SN predefined topic formatting; MIB roundtrip; CoAP counter; HTTP hex counter; ancillary alignment/bounds; NBNS offset guards. Source-bound native suites and individual qualifications are recorded. |
| [DHCP/DHCPv6 boundaries](dhcp-runtime-boundaries-20261228/README.md) | Append arithmetic, T2 calculation, parser/logger counters, ORO byte traversal and Common/debug.c counter width. |
| [DNS-SD formatter composition](dns-sd-combined-20261230/README.md) | Five applied formatter repairs, including the NSEC bitmap capacity check; combined native matrix and source checks pass, formal revalidation pending. |
| [DHCPv6 follow-up composition](dhcpv6-combined-20261230/README.md) | Five applied repairs: scanner cursors, no-RTOS relay shutdown, non-Ethernet DUID compilation and bounded status logging. Combined native and policy/feature checks pass; formal revalidation pending. |
| [TFTP client composition](tftp-combined-20261230/README.md) | Request-format rejection with transient retries preserved; local ReadFile count prevents destination/count alias from changing the copy bound. Combined native regressions pass; formal/caller qualifications retained. |
| [DHCPv6 DNS arrays](dhcpv6-dns-array-traversal-20261228/README.md) | Copy each DNS address from byte payload instead of traversing a declared one-element array. [Combined source/patch index](dhcp-implementation-fix-index.json). |
| [IGMP/MLD](igmp-mld-multicast-boundaries/README.md) | Reject unsupported port counts, bound mask shifts, correct QQIC/response display fields and widen name lookup counters. |
| [NTP/DNS bounds](ntp-dns-bounds/README.md) | Remaining extension length, poll-shift range, correct size format and SRV fixed/target bounds. |
| [Conflict names](mdns-name-conflicts/README.md) | Bounded decimal suffix increments and capacity-based name changes, with explicit exhaustion/truncation policy. |
| [Allocation headers](udp-ip-link-allocation/README.md) | Reject unrepresentable payload-plus-header lengths in UDP/IP/Ethernet/PPP before allocation. |
| [IPv6 global index](ipv6-global-index/README.md) | Guard global index before adding one, including getter/state/setter paths. |
| [Modbus bit counts](modbus-bit-response/README.md) | Overflow-free expected response count; low-level defensive hardening beyond the public quantity checks. |
| [LLDP elements](lldp-tlv-and-power-extension/README.md) | Reject element lengths that wrap or exceed the 9-bit field; write the two missing 802.3 power bits. Native regressions pass; not reviewed. |
| [Batch 1000 boundaries](batch-1000-boundaries/README.md) | Buffer, length and error-code fixes in 20 files (PPP, WebSocket, SMTP, SNMP, HTTP, BSD sockets, LLDP MIB, eight drivers). Five files reproduced and retested natively; not reviewed. |
| [OID capacity](oid-subidentifier-boundary/README.md) | Local serialization helper uses remaining capacity; matching helper/MIB wrapper annotations updated. |
| [DNS encoded comparison](dns-encoded-compare/README.md) | Resolve compressed names before comparing termination, and compare complete binary labels with ASCII case folding. |
| [MQTT-SN logging and CoAP observers](mqtt-sn-coap-bounded-inputs/README.md) | Bound PINGREQ string output and validate token length before observer writes; permit NULL for an empty token without calling memcpy. |
| [Modbus guarded-read evidence](modbus-guarded-read/README.md) | Three native handler matrices and a callback-preserving Holding proof context; general modular proof remains open. |
| [Modbus logging contracts](modbus-logging-contracts/README.md) | Imported annotation-only requirement that logging terminate; backend implementation proof remains separate. |

Existing proof reports retain their original wording and
captured hashes, including statements that the old source was unchanged. Those
historical statements are superseded for the current checkout by these fix records.

## Previously applied repairs, now indexed here

| Historical record | Applied repair |
| --- | --- |
| [Core findings](../proof/frama-c/core/FINDINGS.md) | IPv6 don't-fragment return, four timeout conversions and TCP option length. |
| [IPv4 prefix](../proof/frama-c/codebase/PREFIX_FIX.md) | Unsigned prefix-mask shift. |
| [Runtime fixes](../proof/frama-c/codebase/RUNTIME_FIXES.md) | MIB spin-lock overflow, SNMP signed decoder shift and HTTP content-length formatting. |
| [Range repair](../proof/frama-c/codebase/RAND_RANGE_REPAIR.md) | Full-width bounded-range arithmetic. |
| [MAC byte shifts](../proof/frama-c/codebase/MAC_BYTE_SHIFT_REPAIR.md) | Cast before promoted byte shifts. |
| [MAC word shifts](../proof/frama-c/codebase/MAC_WORD_SHIFT_REPAIR.md) | Cast before promoted word shifts. |
| [MAC address indices](../proof/frama-c/codebase/MAC_THIRD_ADDRESS_REPAIR.md) | Correct address-byte indices. |
| [SPI shifts](../proof/frama-c/codebase/SPI_BYTE_SHIFT_FIX.md) | Cast callback result before shifting. |
| [MQTT-SN byte patch](../proof/frama-c/codebase/mqtt-byte-safety-fixes.patch) | Use explicit Will-message length and unsigned short-topic bytes. |

These records retain their own proof scope; registration here does not rerun or
recertify them. The IPv4 hole-return temporary is a diagnostic refactoring, not an
additional defect repair. Analyzer/model issues remain under `proof/frama-c/bugs/`.

## Unresolved findings and proof status

[Pending findings](PENDING.md) records remaining semantic, ownership, configuration
and outside-contract questions. A missing proof is not automatically a code defect.
Every new implementation change requires source-bound revalidation of the affected
functions and callers; native regressions do not establish complete Frama-C proofs.
The approved source baseline records authorization and exact source, not proof
acceptance. Central integration receipts preserve the earlier queue before marking
affected entries for revalidation.
