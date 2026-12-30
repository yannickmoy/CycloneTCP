# DHCP and debug runtime boundary repairs

Applied directly on 2026-12-28 under the user's implementation-fix authorization. No commit was made. `original/` preserves the six immediate pre-edit files (including their existing annotations); `implementation.patch` is relative to that dirty baseline, not upstream. `source-manifest.json` binds before/after hashes. These are native-tested implementation repairs, **not new Frama-C certificates**. Historical investigations remain bound to their original source/model/configuration.

## Changes and rationale

| Source/function | Defect and repair | Regression scope |
|---|---|---|
| `dhcp/dhcp_common.c:dhcpAddOption` | A `SIZE_MAX` count could wrap the sum and permit a write before the allocation. Check count, header capacity and payload capacity with short-circuited subtraction before arithmetic/writes. Preserve NULL, short-message, NULL-payload and oversized-option error precedence. | Actual original ASan failure; repaired rejection with unchanged count. Ordinary append/exact-capacity/error-precedence paths pass in both versions. Malformed count is outside earlier proof candidate domains; no network reachability claimed. |
| `dhcpv6/dhcpv6_common.c:dhcpv6AddOption/ dhcpv6AddSubOption` | Same capacity-sum wrap. Use the same subtraction checks. Suboption construction now rejects NULL count and a base length that cannot contain the new suboption in its 16-bit wire length. | Actual v6 append ASan failure; suboption count wrap and base-length truncation are failed original return assertions, not sanitizer failures. NULL count is an actual UBSan load. Fixed cases reject before writes. The base-limit fixture intentionally supplies inconsistent message/base length; ordinary valid nested append remains tested. Base-option location/storage ownership is still a caller obligation. |
| `dhcp/dhcp_client_misc.c:dhcpClientParseAck` | Default `leaseTime * 7 / 8` wraps 32-bit multiplication for legitimate finite long leases. Split quotient/remainder: `7*(lease/8) + (7*(lease%8))/8`. | Exact assignment extracted from each source version, compiled under actual project headers and checked against independent uint64 arithmetic for 8 edges and 1,000,000 deterministic values. This is not a full ACK/backend/callback test. Explicit T2 and infinite-lease branches are unchanged. |
| `dhcpv6/dhcpv6_debug.c:dhcpv6DumpOroOption` | The declared `requestedOption[1]` is indexed past element zero for ordinary multi-code ORO payloads. Traverse the actual flexible byte payload with `LOAD16BE`. Preserve cached option count, output labels/order and endian values. | Source-exact direct target with real logging/no-RTOS/endian bodies: original bounds-strict diagnoses index 1 in `uint16_t[1]`; fixed three-word output matches codes 1, 23 and 65535. Whole debug TU still has unrelated format failures. This does not promise safety after arbitrary callbacks free the option. |
| `dhcpv6/dhcpv6_common.c:dhcpv6GetOption` | `uint_t` cursor wraps when a valid size_t option region crosses 4 GiB. Use size_t and remaining-length checks, avoiding additive bounds overflow. | Actual sparse 4 GiB+4 valid region, 65,536 large options followed by target option: fixed returns the target; original reaches a 5-second timeout. Source arithmetic explains the old wrap; timeout alone is not a proof of infinite execution. Ordinary match/malformed/truncated/zero cases remain covered. |
| `dhcp/dhcp_common.c:dhcpGetOption` | Addition-based payload bound can wrap at very large size_t offsets. Compare payload with remaining length after the already-checked header. | Ordinary original/fixed getter cases plus strict whole-source compilation. Extreme SIZE_MAX allocation is not executed. Existing conservative ACSL clauses remain; no refreshed proof claim. |
| `dhcp/dhcp_debug.c:dhcpDumpMessage` | uint_t option cursor is narrower than size_t input length. Change it to size_t and use a subtraction-based payload bound. | Strict enabled whole-TU syntax, source-extracted actual counter declaration crossing UINT_MAX; no multi-gigabyte full logger/callback test. Later live header mutation and lifetime remain outside this repair. |
| `Common/debug.c:debugDisplayArray` | uint_t cannot enumerate a size_t array above UINT_MAX and wraps. Use size_t. | Real unchanged output for zero/17-byte arrays in both versions; actual counter-declaration arithmetic crosses UINT_MAX in fixed code. No billions-of-lines output run. Stream/ownership behavior is unchanged. |

For T2, write `lease=8q+r`, with `0<=r<8`. The expression computes `7q+floor(7r/8)=floor(7*lease/8)`; neither product nor sum exceeds uint32 for a uint32 lease. This avoids relying on a wider production integer operation.

## Validation and replay

From any directory:

```sh
python3 /home/moy/framac_by_llm_project/CycloneTCP/fixes/dhcp-runtime-boundaries-20261228/run_regression.py --out /absolute/fresh/output
python3 /home/moy/framac_by_llm_project/CycloneTCP/fixes/dhcp-runtime-boundaries-20261228/capture_syntax.py --out /absolute/fresh/syntax-output
```

The scripts derive the project root and use fresh output directories. `run_regression.py` enables both client families only in its generated test profile, links actual common/endian/no-RTOS/array source, and uses `-Werror=format`, ASan, UBSan and explicit `bounds-strict`. It extracts the complete ORO definition with its real global tables; no successful backend replacement. `large-get` reserves about 4 GiB virtual memory and touches about 256 MiB physical pages; it is a bounded regression, not an ordinary network claim.

Successful run: `worker-dhcp/tmp/runtime-repairs-regression-02`. Both builds and both ordinary modes pass. All nine repaired boundary modes pass; originals exhibit the distinct failures recorded above. Fixed T2 performs 1,000,008 comparisons. `counter-width` uses actual declarations in a small arithmetic harness; it is not the complete logger/parser body. Build/run argv, stdout/stderr, generated source and input hashes are retained. The first attempt failed to link because its local profile left DHCP client features disabled. It executed no native programs; exact original scripts are preserved in `test-history/attempt01-*`, and the only preparation correction enabled those features locally. No production global config was changed.

`runtime-repairs-syntax-01` captures 119 actually consumed source/header/config dependencies before and after the original/fixed strict whole-source checks, all unchanged. Four source pairs pass. The original and fixed client-misc TU retain six size_t format errors; the original/fixed DHCPv6-debug TU retain two. This profile issue is reported separately, not suppressed or fixed here. This later syntax capture is **not retroactive full header/SDK capture for regression-02**; regression-02 pins its actual source units/argv, and syntax-01 provides its own contemporaneous dependency scope.

## Remaining limits

- Reentrant stdio callbacks can mutate/free storage between target/helper reads. Snapshot or ownership policy needs separate design; this patch does not claim arbitrary callback safety.
- IA nested live-length shrink, prefix depth, DNS trailing-array indexing, general dispatcher/formatter contracts and other pending findings remain separate.
- Full native format ABI repair belongs to the coordinator's shared-profile decision; `compiler_port.h` and global config are unchanged.
- No installation/model/registry/integrity-tool changes. Existing annotations were retained; touched functions and callers need separate proof refresh if a current certificate is desired.

Historical evidence: worker `HANDOFF.md` count-wrap boundary, `HANDOFF_CLIENT_SEND.md` explicitly failed sanitizer control and separate BOOTP corruption observation, and the ORO task's source/declared-array audit. The original ORO formal run was closed intact before main edits; its native stage had not started. It is not recertified by these tests.
