# dhcpv6-status-message

Confirmed length-delimited status-string over-read.

Accepted empty and nonterminated status payloads over-read with actual libc because the body used %s. Cache the validated extent and emit bounded characters, stopping at NUL.

Applied to the main source in [the combined repair](../dhcpv6-combined-20261230/README.md). Scoped combined native validation is complete; final formal revalidation is pending and no full proof or acceptance is claimed.

Historical784 cases/9409 checks plus real /dev/full. Backend calls/lock frequency change; arbitrary callbacks can still mutate/free data. No lifetime/reentrancy guarantee. Whole-TU PRIuSIZE strict failure remains separate.

See [record.json](record.json) for before/after hashes and [evidence-index.json](evidence-index.json) for immutable historical evidence. The [original preparation package](/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-fix-integration-20261229/delivery/fixes/dhcpv6-status-message) retains the individual replay commands and original findings. Individual historical tests do not validate the combined source.
