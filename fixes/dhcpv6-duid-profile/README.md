# dhcpv6-duid-profile

Confirmed non-Ethernet compilation defect.

Replace the undeclared interface identifier with context->interface in the EUI64 branch; Ethernet target tokens stay unchanged.

Applied to the main source in [the combined repair](../dhcpv6-combined-20261230/README.md). Scoped combined native validation is complete; final formal revalidation is pending and no full proof or acceptance is claimed.

Build repair, no vulnerability or DUID/security claim. Historical107527 checks/variant with finite correlated EUI patterns. ETH-off/VLAN-off supplement is separate from the earlier mixed profile; no whole-library feature certificate.

See [record.json](record.json) for before/after hashes and [evidence-index.json](evidence-index.json) for immutable historical evidence. The [original preparation package](/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-fix-integration-20261229/delivery/fixes/dhcpv6-duid-profile) retains the individual replay commands and original findings. Individual historical tests do not validate the combined source.
