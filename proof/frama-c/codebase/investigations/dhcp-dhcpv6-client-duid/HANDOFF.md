# DHCPv6 GenerateDuid — source-bound unresolved investigation

Target: `dhcpv6/dhcpv6_client_misc.c:dhcpv6ClientGenerateDuid:1`. Reviewed, accepted and certified are all false.

The original non-Ethernet branch does not compile: `interface` is undeclared at the DUID EUI-64 copy. The private repair uses `context->interface->eui64`; no main source was changed. The enabled-Ethernet preprocessed unit is token-identical between original and repaired views.

Implementation patch: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-duid-profile-fix/fixes/dhcpv6-duid-profile/implementation.patch` (SHA-256 `401162de76842fc68828c28f3a697fed83a11d2cbf737d740c65718202bffdf5`). Archived original C/H and candidate C are in the same dedicated fixes directory.

## Formal evidence

- `target-original`: 5/21 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `target-scoped`: 24/34 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-nic`: 38/48 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `ordinary-init`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-lock`: 8/10 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-target`: 0/1 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `missing`: 8/20 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-byte`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `proofDuid-modular`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `proofParent-modular`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `proofInit-modular`: 0/5 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDuid-combined`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `proofParent-combined`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `proofInit-combined`: 20/25 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.

Separate ETH-disabled/VLAN-disabled profile (other subfeatures retained):
- `target-repaired`: 3/12 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `target-scoped`: 12/21 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `ordinary-init`: no successful nonempty export; model warnings and skipped checks remain diagnostic.
- `helper-lock`: 8/10 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `false-target`: 0/1 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `missing`: 8/14 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `false-byte`: no successful nonempty export; model warnings and skipped checks remain diagnostic.
- `proofDuid-modular`: no successful nonempty export; model warnings and skipped checks remain diagnostic.
- `proofInit-modular`: 0/5 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `proofDuid-combined`: 2/2 exported Valid/total; model warnings and skipped checks remain diagnostic.
- `proofInit-combined`: 6/8 exported Valid/total; model warnings and skipped checks remain diagnostic.

All counts remain contract/model-relative diagnostics. The candidate does not establish a general byte-encoding theorem. Packed byte-to-word memory/initialization and frame obligations, NIC recursive reached facts, `compared_zero`/`next_reached` cuts and memcmp model boundaries remain explicit. No prior helper result is treated as an accepted provider.

The initial three and supplemental two Eva fixtures use actual bodies. Quantified reached requirements/invariants cannot be evaluated fully; parent-address copy is Unknown. Completed Eva is not alarm-free closure. Combined schedules are distinct finite entry-context evidence. Full seven-column CSVs retain literal continuation lines and Dead paths; dependencies/From rows are archived separately from WP frame claims.

## Native repair regression

- `ethernet-original`: 107527 checks, 10-byte DUID; strict ASan/UBSan build, actual target/NIC/Init/no-RTOS bodies, real libc linkage.
- `ethernet-repaired`: 107527 checks, 10-byte DUID; strict ASan/UBSan build, actual target/NIC/Init/no-RTOS bodies, real libc linkage.
- `nonethernet-repaired`: 107527 checks, 12-byte DUID; strict ASan/UBSan build, actual target/NIC/Init/no-RTOS bodies, real libc linkage.
- Supplemental VLAN-off `nonethernet-repaired`: 107527 finite checks, 12-byte DUID; separate capture, no enabled-profile transfer.

The Ethernet matrix covers 256 correlated address patterns, counts 0–5, five first-MAC positions and terminating/cyclic four-node parent topologies. The non-Ethernet branch repeats each of 256 correlated EUI-64 patterns 60 times; count/topology are unused in that branch. Neither is exhaustive 48/64-bit address coverage. Each of 15,360 direct cases checks return, length, header, address and complete context/interface/network byte frames. Seven actual Init success/error checks follow. Native tests are finite observations, not proof for arbitrary counts/heaps. Repaired-only NULL context/interface controls bind actual first UBSan member-access sites; false-fixture aborts are deliberate controls. Original non-Ethernet cannot produce an executable.

## Domains and provenance

Enabled-profile conditional termination, normal return, bounded clientId/clientIdLen writes, result NO_ERROR, output length and initialization. No universal byte-encoding postcondition proposed. Output ranges writable; interface field initialized/readable. VLAN reached MAC/parent facts and network count apply only under reached feature branches. No whole-context initialization or blanket separation. Return-node MAC initialization requirement includes the count limit and is stronger than NIC's own strict-less loop domain; caller obligations remain explicit.

Actual nicGetLogicalInterface and its recursive reached relation, compared_zero and next_reached cuts; installed memcmp/local string model; Typed packed byte/word/union and RTE coverage limitations. Private prototype repeats exact existing NIC C contract while original public weak declaration remains. No accepted helper certificate transfer. Actual Init, netLock/netUnlock and noRTOS mutex bodies included. Header lock clauses merge into actual definitions despite extraction omitting a C comment separated by #endif.

First command-define attempt measured ETH_SUPPORT ENABLED twice and is ineffective for nonEthernet coverage. Fresh private net_config includes exact generated baseline then overrides only ETH_SUPPORT. ETH_VLAN_SUPPORT stays ENABLED. NonEthernet strict repaired target whole TU compiles; original core/net.h MAC predicate prevents Frama parsing for that profile. No global annotation or feature workaround installed. The mixed ETH-off/VLAN-on configuration also selects NIC code that expects MAC storage; its annotation failure is retained as a profile boundary, not a separately established production defect. The supplemental VLAN-off run independently exposes the original undeclared identifier after that boundary is removed.

Six initial native fixture syntax failures arise from unistd.h after os_port.h sleep macro. Fresh native-only copy moves only that include before project headers; corrected six strict checks separate. First setup reader rejected a line-wrapped Frama ensures label; fresh whitespace-aware reader preserves the failure. No substantive proof/native retry.

Fresh diagnostic fixed15s original baseline: independent and combined timeouts; generated Eva context has Unknown properties. Empty SDK fingerprint retained. Separate setup/proof/native phases capture751 installed files and32376 SDK files contemporaneously.

Zero substantive contract refinements. Profile/include/reader preparation corrections are separately preserved; at most two substantive refinements authorized, not required for qualified handoff.

One separately mapped ETH-disabled/VLAN-disabled profile (directory label coherent) preserves every target/helper contract and body. Other Ethernet subfeature flags remain as measured; this is not a whole-library configuration certificate and does not close enabled or mixed-profile obligations. No contract refinement.

Modular first/copied assertions request byte semantics absent from the candidate postcondition; no successful byte-copy provider is assumed. The actual Init has weak original clauses; its general closure and caller obligations remain open. No OOM allocation path occurs in this target/Init sequence. Fixtures initialize large interface/network objects; no isolated comparison attributes their wall timeouts exclusively to a target or helper.

Named false_effect uses an explicit property filter in the same Typed/RTE/par1 stage; its one goal is not full target RTE coverage. Missing-requirement controls violate coupled storage assumptions and do not establish each condition independently necessary. Native excluded controls are source-bound NULL-member diagnostics; false-fixture controls must reach CHECK 8 after seven passing direct checks.

First final validator exit1/stable: the negative-control name matcher also selected a successful setup *-negative-syntax command. Fresh reader limits sanitizer-control interpretation to native phase. No report/source/native/proof rerun; original reader/output/map preserved.

No callbacks are invoked by GenerateDuid/NIC; the actual Init caller only copies callback pointers before generating the DUID. Its general alias/lifetime/settings domain remains separately unproved. No allocator/network success substitute or primitive/security property is present.

Closed phases carry complete 751 installed model/driver/header and 32,376 SDK inventories. Validation totals: `{"argv": 169, "complete_wp": 16, "csv_files": 21, "csv_rows": 33764, "eva_attempts": 5, "malformed_diagnostic_csv": 0, "wp_attempts": 25}`. First recorded 31 policy and 15 feature tests passed; all 35 prior seals were rehashed unchanged.

## Replay

Use singleton selection.json with run_baseline_full.py --assets --out. Baseline native SDK absence is explicit. prepare_replay.py --assets captured-task --run fresh-baseline --out fresh-assets --profile initial rebases exact private profile include; use --assets supplemental-task --profile vlan-off for the separate ETH/VLAN-disabled staging; run generated setup/proof/native commands sequentially. Native source stays original actual bodies plus the isolated repair; source compatibility is independently required.

--baseline --assets --phase (repeat) --sdk (repeat) --out [--reference historical-goal-keys.json]; read-only, no analysis/tests rerun. Verdict variance allowed, exact successful goal keys compared when reference supplied.

Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-duid-final-tools-v2/validate_replay.py`; historical goal keys: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-duid/final-validation-02/goal-keys.json`. The portable preparer rebases only the explicit fresh baseline path; it does not claim old source compatibility with a later main tree.

All raw attempts, failed preparation histories, source/config/header hashes, actual ordered argv, goals, warning matrix, native symbols/linkage and tests remain local and immutable after sealing. Root owns integration and acceptance.
