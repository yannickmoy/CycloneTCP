# Remaining qualified findings

These observations remain reported, not silently counted as repaired or dismissed.
They need the stated requirement/caller investigation before further implementation
changes. Historical reports and raw evidence remain authoritative for their exact
source versions. Native failure outside a contract does not establish a reachable
network failure.

| ID | Evidence | Classification and next decision |
| --- | --- | --- |
| P01 | [DHCP pending record](dhcp-pending-callback-profile-findings.md) | Callback-induced lifetime and nested remaining-length/depth changes: determine supported callback effects and ownership, then repair or specify them. A cached elapsed-time scalar is excluded from the later-read family. |
| P02 | [IGMP/MLD record](igmp-mld-multicast-boundaries/README.md) | FlushReportRecords can ignore a later send error in constructed multi-record states; establish ordinary caller reachability and required partial-send/error semantics. |
| P03 | [IPv4 source comparison](../proof/frama-c/codebase/IPV4_SOURCE_COMPARE.md) | Duplicate-containing arrays do not implement mathematical set equality. Establish whether source lists must be unique before changing comparison semantics. |
| P04 | [IPv4 filter derivation](../proof/frama-c/codebase/IPV4_FILTER_DERIVE.md) | Saturated bounded union drops an insertion and ignores its resource error. Select the required resource-exhaustion policy; no complete-union theorem is claimed. |
| P05 | [Modbus lifecycle](../proof/frama-c/codebase/MODBUS_SERVER_ENTRY.md) | No-RTOS Stop preserves running in constructed closed/NULL-listener states. Investigate successful Start/Stop reachability and lifecycle policy before changing shared state ownership. |
| P06 | [NTS retry timing](../proof/frama-c/codebase/NTS_NTP_TIMEOUT.md) | A manually supplied high retry interval wraps before the cap. Determine reachable interval invariants and required saturation semantics; ordinary initialization/cap behavior is separate. |
| P07 | [HTTP content length](../proof/frama-c/codebase/HTTP_CONTENT_LENGTH.md) | Empty/overflow decimal inputs and input/bodyLen aliases have surprising results. Review accepted syntax, conversion-error handling and caller separation before claiming protocol compliance or selecting a repair. |
| P08 | [MQTT-SN sends](../proof/frama-c/codebase/MQTT_SN_PREDEFINED_SEND.md) | Predefined stale formatting is repaired. Metadata changes after a transport error still need an explicit retry/state-machine policy. |
| P09 | [HTTP percent decoder](../proof/frama-c/codebase/HTTP_PERCENT_DECODE.md) | Forward overlap overwrites the terminator outside the explicit separation domain. Investigate caller overlap requirements before supporting that case. |
| P10 | [Modbus client init](../proof/frama-c/codebase/MODBUS_CLIENT_INIT.md) | NULL default network context violates initialization-order requirements; not established as a valid-input failure. |
| P11 | [Client transport](../proof/frama-c/codebase/MODBUS_TRANSPORT_NULL.md), [server transport](../proof/frama-c/codebase/MODBUS_SERVER_TRANSPORT_NULL.md) | Direct low-level NULL socket misuse reaches invalid member access. Establish public caller/state guarantees or choose defensive return behavior. |
| P12 | [MQTT-SN Will](../proof/frama-c/codebase/MQTT_SN_WILL_SETTER.md) | NULL zero-length memcpy lies outside the recorded pointer domain. Decide whether the public API should admit NULL for an empty value. |
| P13 | [LLDP flags](../proof/frama-c/codebase/LLDP_CHANGE_FLAGS.md), [NIC identifiers](../proof/frama-c/codebase/NIC_IDENTIFIERS.md) | TX/RX-disabled LLDP and VMAN-only NIC configurations reference unavailable fields. Confirm supported feature combinations; these failing builds are not accepted proof profiles. |
| P14 | [Compilation environment](../proof/frama-c/codebase/COMPILE_ENV.md), [DHCP profile record](dhcp-pending-callback-profile-findings.md) | Native64 size_t versus PRIuSIZE/%u mismatch persists in several translation units. Resolve verification ABI/production-port support rather than silently changing the shared profile. |
| P15 | [DNS send context](../proof/frama-c/codebase/PARALLEL_DNS_CLIENT_SEND_SELECT.md), [mDNS receive](../proof/frama-c/codebase/PARALLEL_MDNS_RECEIVE.md) | Callback lifetime and off-domain encoder-overlap controls require ownership/separation decisions; SRV byte-boundary defects are repaired separately. |
| P16 | [MIB OID encoding](../proof/frama-c/codebase/MIB_OID_ENCODE.md) | Cursor/output alias can alter later cursor reads. Overflow check is repaired, but overlapping metadata/output still requires a defined API policy; current contract requires separation. |
| P17 | [MIB object identifiers](../proof/frama-c/codebase/MIB_OBJECT_IDENTIFIER.md) | The OR-to-add repair validates one-byte roundtrips. Broader first-two-arc validity and representation semantics need further review. |
| P18 | [Ancillary traversal](../proof/frama-c/codebase/CMSG_NEXT.md) | Function alignment/bounds repaired on the recorded ABI. Macro-only arbitrary size overflow and pointer provenance remain caller obligations or further portability work. |
| P19 | [IPv4 router alert](../proof/frama-c/codebase/IPV4_ROUTER_ALERT.md) | Zero-chunk or insufficient-headroom writes violate the required contiguous writable span. No ordinary caller failure established. |
| P20 | [DNS/mDNS lane reconciliation](ntp-dns-bounds/FINDING_RECONCILIATION.md) | Malformed-name zero-length encoding, ignored UDP errors, repeated records, clock-read ordering and TTL multiplication retain their handoff evidence. Determine accepted inputs and required error/timing behavior before classifying necessary repairs. |
| P21 | [TFTP server stop](tftp-server-stop-candidate/README.md) | Source-only no-RTOS restart candidate: Stop leaves `running` set while Start rejects it. Confirm actual lifecycle behavior and RTOS ownership before repairing; no native witness or implementation change yet. |

Not production defects by themselves: Typed byte/union/frame disagreements in
[PPP](../proof/frama-c/codebase/PPP_FRAME_HEADER.md),
[NBNS](../proof/frama-c/codebase/NBNS_NAME_ENCODE.md), and
[IPv4 statistics](../proof/frama-c/codebase/IPV4_ERROR_STATS.md); Unknown obligations,
timeout, unsupported guards, library-model translation failures, incorrect initial
test expectations and missing captures. These remain proof/model work with their
original counterexamples and limitations; no source fix is invented to hide them.

## Applied compositions awaiting formal revalidation

[DNS-SD formatter composition](dns-sd-combined-20261230/README.md): five encoder/capacity repairs are integrated with completed combined native validation. Final formal and caller revalidation remain pending. This is separate from the requirement-dependent findings above.

[DHCPv6 follow-up composition](dhcpv6-combined-20261230/README.md): five repairs
are applied with combined native validation and source-policy checks. General
formal and affected-caller revalidation remains queued.

[TFTP client composition](tftp-combined-20261230/README.md): both repairs are
applied and native regressions pass. Bounded formal results and the corrected
alias-caller fixture are recorded separately; current-source general proofs
and affected-caller closure remain open.
