# dhcpv6-client-option-cursors

Confirmed skipped-prefix packet option misparse; additional width hardening.

Actual Advertise/Reply and one-chunk ProcessMessage paths interpreted embedded IA_NA-shaped bytes inside a skipped unknown payload. Advance relative to the returned option; use size_t for top-level cursors.

Applied to the main source in [the combined repair](../dhcpv6-combined-20261230/README.md). Scoped combined native validation is complete; final formal revalidation is pending and no full proof or acceptance is claimed.

Historical actual184-byte witness and2002 ordinary checks/view. Width change is defensive; no huge-input/pointer-range theorem. Individual repair suite retained original IA_NA helper, so the combined two-level repairs require fresh joint regression.

See [record.json](record.json) for before/after hashes and [evidence-index.json](evidence-index.json) for immutable historical evidence. The [original preparation package](/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-fix-integration-20261229/delivery/fixes/dhcpv6-client-option-cursors) retains the individual replay commands and original findings. Individual historical tests do not validate the combined source.
