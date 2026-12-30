# Coordinator implementation repairs, 2026-12-28

These are direct production edits authorized by the user. [changes.patch](changes.patch)
and [record.json](record.json) identify originals, changes and native results. Original
files are in `before/`; archived IPv6 and baseline files are preparation snapshots,
not additional changes claimed by this package. Formal revalidation remains pending.

| Repair | Rationale and original finding | Fresh validation |
| --- | --- | --- |
| Modbus Holding/Input/ReadWrite register handlers | [Failed read](../../proof/frama-c/codebase/MODBUS_READ_FAILURE.md) and [ReadWrite](../../proof/frama-c/codebase/MODBUS_READWRITE_FAILURE.md): use callback output only on success; preserve unlock and error return. | Independent side package at `/home/moy/framac_modbus_guarded_read_20261228`; see its final source-bound report. |
| MQTT packet identifier | [Requested next ID](../../proof/frama-c/codebase/MQTT_PACKET_ID.md) must determine predecessor, rather than the old context ID. | `mqtt-01`: all requested IDs1..65535 with four old IDs, through setter and actual subscription formatter. |
| MQTT-SN predefined subscriptions | [Stale packet](../../proof/frama-c/codebase/MQTT_SN_PREDEFINED_SEND.md): invoke the formatter for predefined IDs as well as normal/short topics. | `mqtt-sn-01`:393,214 calls, including all nonzero16-bit IDs and three transport results; actual formatter/lookup helpers, captured transport. |
| MQTT capacity arithmetic | [Scalar](../../proof/frama-c/codebase/MQTT_SCALARS.md), [header](../../proof/frama-c/codebase/MQTT_HEADER_DECODE.md), [string](../../proof/frama-c/codebase/MQTT_STRING.md), [string encoding](../../proof/frama-c/codebase/MQTT_STRING_ENCODE.md), [data](../../proof/frama-c/codebase/MQTT_SERIALIZE_DATA.md), [PUBLISH](../../proof/frama-c/codebase/MQTT_PUBLISH_FORMAT.md): reject before overflowing sums. | `mqtt-01`:537,417 counted calls across ID and capacity cases, plus two invalid setter checks. Includes SIZE_MAX cursor/payload boundaries and protocol-length rejection. |
| MIB first OID byte | [Roundtrip defect](../../proof/frama-c/codebase/MIB_OBJECT_IDENTIFIER.md): add second arc instead of OR. | `mib-01`, refreshed `mib-02`:1,025 calls each; every one-byte encoding, both representations and capacity failure. Not a complete wider OID specification. |
| CoAP name lookup | [Counter width](../../proof/frama-c/codebase/COAP_PARAM_NAME.md): use size_t to traverse a size_t count. | `coap-02`:513 finite calls plus source-level counter-width argument; no enormous table execution. |
| HTTP hex encoding | [Signed reverse index](../../proof/frama-c/codebase/HTTP_HEX.md): count down using size_t and decrement before access. Matched contracts retain output-extent and alias requirements. | `http-02`:8,194 calls, lengths0..4096, disjoint and in-place outputs. Giant buffers were not executed. |
| Ancillary header traversal | [Alignment and overflow](../../proof/frama-c/codebase/CMSG_NEXT.md): align by size_t, check rounding and remaining extent before advancing. | `cmsg-01`:70,722 calls. Recorded ABI has CMSGHDR alignment equal to sizeof(size_t). Input pointers must still designate valid related storage; arbitrary CMSG_SPACE macro arithmetic is not covered. |
| NBNS name parse/compare | [Wrapping offset](../../proof/frama-c/codebase/NBNS_NAME_PARSER.md): use ordered subtraction checks before reading. | `nbns-03`:200 calls, normal padded names, endpoint/wrap rejection and unused NULL pointers. Existing callers use fixed offsets; no network exploitability claim. |

`run_regressions.py SUITE --out FRESH` builds actual production translation units
with the recorded native configuration, ASan/UBSan, real libc and retained dependency
hashes. It records compiler, arguments, logs and before/after inputs. The MQTT-SN
transport wrapper records bytes without network traffic. All successful captures
report stable inputs; their exact source versions remain authoritative if later
annotations or dependent files change. Native success is not a full Frama-C proof.

The initial runner and CoAP fixture are preserved in `history-01/`. `coap-01` failed
to compile because the fixture omitted its option header. `http-01` and `nbns-01`
failed before running subprocesses due to wrong historical profile paths; their
new failure notes are retrospective descriptions, not reconstructed raw logs.
`nbns-02` exposed an incorrect fixture expectation for a NUL-encoded name; its
fixture is preserved, and `nbns-03` uses the actual space-padded representation.
No failed attempt is counted as a pass. The successful earlier suites retain their
original runner hashes; routine reader/config corrections did not rerun them.

The OID helper capacity repair later updates MIB wrapper annotations without changing
their C bodies. It has a [separate record](../oid-subidentifier-boundary/README.md).
The MIB roundtrip was rerun after that local-library change. MQTT-SN metadata after
a transport error remains a separately recorded semantic question.
