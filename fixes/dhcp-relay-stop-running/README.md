# dhcp-relay-stop-running

Confirmed no-RTOS lifecycle state defect.

Actual public Init/Start/Stop/Start retains running=1 and restart error581 before repair, with1/3/8 client slots. The guarded write clears running only under NET_RTOS_SUPPORT==DISABLED after socket cleanup. RTOS task ownership is unchanged.

Applied to the main source in [the combined repair](../dhcpv6-combined-20261230/README.md). Scoped combined native validation is complete; final formal revalidation is pending and no full proof or acceptance is claimed.

Finite actual no-RTOS lifecycle with zero enumerated interfaces; task creation does not execute its dummy task. No live service or remote claim; active socket cleanup proof and RTOS synchronization remain open.

See [record.json](record.json) for before/after hashes and [evidence-index.json](evidence-index.json) for immutable historical evidence. The [original preparation package](/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcp-fix-integration-20261229/delivery/fixes/dhcp-relay-stop-running) retains the individual replay commands and original findings. Individual historical tests do not validate the combined source.
