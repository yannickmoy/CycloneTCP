# ARP state and actual clock candidate

The primary adds explicit termination, normal exit, state-value and initialized-timestamp guarantees to the unchanged original C contract. It preserves valid(entry), separation from systemTicks, and both original From clauses. It adds no initialization requirement on prior entry fields and no clock-value equality guarantee.

The helper interface is reused exactly from the private canonical catalog entry for proof/frama-c/models/snmp_boot_clock.h: initialized systemTicks input, termination, no exceptional exit, and result From systemTicks. Its source guard must be satisfied by the measured noRTOS/bare-metal profile and its identity OS_SYSTICKS_TO_MS macro. Resolve @CANONICAL_CLOCK@ from that checked source; never import this template directly. Do not include that proof header or its common_helpers dependencies as extra providers. The actual Common/os_port_none.c body is selected and checked independently; prior SNMP or ARP helper evidence is not transferred.

The target need not read old state, timestamp or queue fields. It calls the actual clock and then writes timestamp followed by state, even for an unchanged state value. No statement preserves a timestamp across an asynchronous clock update. Host-clock and ARP_CHANGE_STATE_HOOK profiles are outside this measured candidate run, not disabled from an originally enabled profile. Any new helper requirement remains an explicit target/caller obligation; no global initialization bridge is assumed. The original C-only header/definition boundary remains recorded; Importer consumption must match a reference with exactly the same additions.

Candidate only: reviewed/accepted/certified=false.
