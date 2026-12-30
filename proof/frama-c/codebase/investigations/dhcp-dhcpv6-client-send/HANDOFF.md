# DHCPv6 SendMessage — unresolved source-bound investigation

Target `dhcpv6/dhcpv6_client_misc.c:dhcpv6ClientSendMessage:1`. Reviewed, accepted and certified are false. No production source or installed model was changed.

Original body and contracts are one diagnostic. The entry-only candidate requires readable initialized context->interface storage, but not pointed-interface validity. It has terminates false/exits true and no normal-return/frame guarantee. This deliberately preserves legitimate readonly/partially initialized real-OOM paths, while admitting unsafe post-allocation input/callback paths; it is not a sufficient safety contract.

The target caches context->interface before actual allocation. OOM returns before interface dereference and all later context fields. Success formats header and options, samples actual clock only when retransmitCount is nonzero, calls addOptionsCallback, scans ORO with the callback-modified length for selected message types, and passes the cached interface with reread context->netContext to actual UDP before actual free. Callback edits of transactionId occur after header formatting. No parseOptionsCallback is involved.

## Formal evidence

- `target-original`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.
- `target-entry`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-allocator`: 189/210 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-resize`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-at`: 43/59 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-free`: 14/18 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-memory`: 7/10 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-options`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-getter`: 12/18 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-elapsed`: 29/35 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-endian`: 4/4 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-udp`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-source`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `ordinary-request`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-range`: 47/48 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-target`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.
- `missing`: 3/8 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-return`: 2/5 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSend-modular`: 2/5 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofRequest-modular`: 0/3 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofReadonlyOom-modular`: 2/5 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSend-combined`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofRequest-combined`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofReadonlyOom-combined`: no successful nonempty export; exit=1, timeout=False, union warning=True, skipped/unsupported checks=True.

39 selected actual helper/ordinary caller definitions in 12 source-specific units retain preambles, globals, exact bodies, C/H declarations and existing merged-contract differences. Typed Undefined array-size, packed/copy/returned-pointer/initialization/union and allocator declaration-definition mismatches remain model/contract gaps. No prior helper count is an accepted provider. Actual no-RTOS malloc/free and actual UDP/IPv6 source selection are used; lower IP send, excluded IPv4 source selection and primitive random-bit bodies are abort-only native boundaries. The initial formal view has39 bodies and retains declaration-only CheckTimeout/DumpHeader/MulticastAddrScope boundaries; corrected native-only view has42. Extra native bodies are not an independent proof certificate.

Only existing functional netGenerateRand/netGenerateRandRange wrapper contracts and bodies are inspected. The primitive bit generator is not analyzed. The ordinary native retry uses actual degenerate range zero, with no primitive invocation or security claim.

ChangeState, getters, checksum and remaining actual bodies are present for Eva/combined/native, but not every body has a separate independent schedule. The functional range helper has existing netGenerateRand contract dependence; no primitive implementation is included. Selecting actual bodies in a combined run does not close independent helper contracts. OOM readonly assertion is explicitly pruned, not a certificate. Actual source has fourteen Send calls in seven FSM handlers (Solicit/Request/Confirm/Renew/Rebind/Release/Decline); only Request is selected as an ordinary body in this batch. Remaining caller contracts are not discharged.

proofSend preserves real OOM versus NO_ADDRESS alternatives. proofRequest's initial count==2 assertion was corrected before the first proof to count==1 or2 because the actual volatile sample may make the deadline future or due; all previous bytes remain. proofReadonlyOom asserts OOM without controlling actual allocation and is an unsafe admitted diagnostic conjecture under successful allocation. Native real pressure is independent, not a formal malloc-failure bridge. General callback/alias/lifetime and ordinary dispatcher/network closure remain open. The readonly-OOM Eva assertion is Valid after the successful-allocation path is stopped by a sure invalid cached-NULL-interface access (entry unit line141); that pruning does not establish unconditional OOM or caller safety.

Each combined result is separate from direct independent proof. Finite Eva/From rows retain every literal CSV field and continuation; Unknown alarms and Dead successors are not caller coverage. Model-aborted false posts are ineffective controls.

## Native observations

Native01 all four builds failed at link time, with no executable or controls. Original/entry normal builds omitted actual CheckTimeout, udpDumpHeader and ipv6GetMulticastAddrScope; OOM builds retained the latter two unresolved functions after section garbage collection. Fresh primary-v6 adds all three unchanged real bodies in existing source-specific units, with zero-goal parse/strict/preprocessing audit before native02. No source/helper contract fix, successful stub, formal retry or counter-oracle correction.

- `original-native`: 47932 checks / 1440 direct cases / one ordinary retry. Finite normal-resource actual UDP ERROR_NO_ADDRESS, packet/old-object frames and selected callbacks; ordinary timeout0 retry. Replacement callback objects are not whole-byte compared. No whole-network or arbitrary-callback closure.
- `original-native_oom`: 4 directly observed OOM returns. Four directly observed real-malloc-pressure OOM returns including readonly mapping/unused NULL interface; no generic resource theorem.
- `entry-native`: 47932 checks / 1440 direct cases / one ordinary retry. Finite normal-resource actual UDP ERROR_NO_ADDRESS, packet/old-object frames and selected callbacks; ordinary timeout0 retry. Replacement callback objects are not whole-byte compared. No whole-network or arbitrary-callback closure.
- `entry-native_oom`: 4 directly observed OOM returns. Four directly observed real-malloc-pressure OOM returns including readonly mapping/unused NULL interface; no generic resource theorem.

Both original and entry views use strict ASan/UBSan builds and actual allocation, option, elapsed/endian, UDP, source-selection and free bodies. A separate plain real-malloc-pressure fixture directly observes four OOM returns including readonly mapping/unused NULL interface. Normal-resource tests are finite observations, not an allocation-success premise. Four entry observers record pointers/counts/packet bytes without replacing values; actual network/backend success is never fabricated.

1440 direct cases per view: three callback modes, ten message type bytes, eight correlated seeds and six ID lengths (0,1,16,130,65536,SIZE_MAX). Oversized option lengths are omitted by the actual helper; target error handling is observed. Selected callbacks add a private option or ORO and mutate context pointers/transactionId. Packet bytes and original context/interface/network frames are checked. Replacement callback interface/network objects are not whole-byte compared. One actual StateRequest retry checks ignored Send error and finite timestamp/count/timeout values; no volatile-clock equality theorem follows. Actual Request also reaches actual CheckTimeout after its retry, including a second volatile clock read and NULL timeoutEvent check; the finite global clock remains unchanged in that native fixture. No equality is assumed in formal proofs.

NULL context violates entry storage. NULL cached interface, callback live-length shrink, callback free and callback NULL netContext satisfy the weak entry-only candidate but exercise unsafe later paths, so they are admitted candidate-domain holes. Actual first sanitizer site/width/region, or ineffective returned control, must be reported from logs. A false fixture assertion is separate from production behavior. Formal false-post/missing requirements remain nonpositive when absent, model-aborted or all-Valid. Actual length-shrink ASan report identifies a wild-pointer READ2 without an allocation interval; its allocation geometry stays unknown. The buffer-freeing callback control produces a UAF READ2 at offset240 in a freed1536-byte region; reported address remains distinct from an inferred load-start claim.

- `native-02/entry-native-negative-null`: exit 1, sanitizer=True, returned=False, source-site match=True, reported READ width=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/entry/native-units/dhcpv6__dhcpv6_client_misc.c:91 `interface = context->interface;`
- `native-02/entry-native-negative-interface`: exit 1, sanitizer=True, returned=False, source-site match=True, reported READ width=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/entry/native-units/dhcpv6__dhcpv6_client_misc.c:143 `iaNaOption.iaId = htonl(interface->id);`
- `native-02/entry-native-negative-shrink`: exit 1, sanitizer=True, returned=False, source-site match=True, reported READ width=2. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/entry/native-units/dhcpv6__dhcpv6_common.c:231 `if(ntohs(option->length) > (optionsLength - i - sizeof(Dhcpv6Option)))`
- `native-02/entry-native-negative-free`: exit 1, sanitizer=True, returned=False, source-site match=True, reported READ width=2. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/entry/native-units/dhcpv6__dhcpv6_common.c:231 `if(ntohs(option->length) > (optionsLength - i - sizeof(Dhcpv6Option)))`
- `native-02/entry-native-negative-network`: exit 1, sanitizer=True, returned=False, source-site match=True, reported READ width=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/entry/native-units/ipv6__ipv6_misc.c:89 `for(i = 0; i < context->numInterfaces; i++)`
- `native-02/entry-native-negative-false`: exit -6, sanitizer=False, returned=False, source-site match=None, reported READ width=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/primary-v6/native.c:71 `else if(!strcmp(argv[1],"false")){direct(3,0,1,2);CHECK(0);}else abort();`

## Provenance and replay

Fresh original fixed15s diagnostic baseline retains Undefined array-size model failures and finite Eva Valid/Unknown/Dead rows. Its automatic SDK fingerprint is empty; all separate setup/proof/native phases capture complete current751 installed-share and32376 SDK files before/after. No retroactive baseline SDK claim.

Preserved source generator failures, absent-adjacent no-RTOS C contract handling and setup01's7 failures caused by an extractor mistaking a multiline helper call for a definition. Fresh balanced attribute/comment-aware declaration matcher fixes only extraction before substantive execution; setup02 passes108 diagnostics,78 body token identities and117 raw C/H boundaries. One caller assertion annotation correction passes3 fresh diagnostics. No production executable/model changes.

No substantive target-domain refinement or formal analysis retry. The target/helper/caller/negative/combined schedules ran once. Native01 retained four linker-only failures and no executable-dependent stages; one fresh extraction correction added three unchanged real helper bodies, then native02 provided the first executable attempts. Counter/source-site predictions were retained or rebound to exact added-body source offsets before execution. Remaining array/contract/callback/resource gaps are handed off rather than forced closed.

Original preview is preserved. Final reporting only removes ambiguous callback-free wording, separates native linker attempts from first executable runs, and explicitly prints unknown numerical widths for NULL-member UBSan diagnostics. No validation/analysis/native/test rerun or evidence change.

Validation totals: `{"argv": 380, "complete_wp": 13, "csv_files": 16, "csv_rows": 43103, "eva_attempts": 3, "malformed_diagnostic_csv": 0, "wp_attempts": 24}`. First recorded31 policy and15 feature tests passed; all 36 prior seals were rehashed unchanged.

Use singleton selection.json with run_baseline_full.py --assets --out, retaining automatic SDK absence. prepare_replay.py --assets historical-task --run fresh-baseline --out fresh-assets copies exact source views and emits setup/proof for the39-body formal view and setup-native/native for the42-body native view using that explicit profile. Run sequentially after stable closures; compare later source hashes independently.

--baseline --assets --phase repeated --sdk repeated --out [--reference historical-goal-keys.json]; read-only, no analysis/tests rerun. Successful nonempty goal identities exact; solver verdict variance permitted.

Replay preparer: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send-final-tools/prepare_replay.py`. Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send-final-tools/validate_replay.py`. Goal identities: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-send/final-validation/goal-keys.json`.

The archive includes all rejected preparation attempts, complete original/candidate C/H and merged contract audits, native preprocessor identities, exact ordered commands, raw reports, installed model/header/toolchain inputs and strict control logs. Native finite results do not prove arbitrary callbacks, resource behavior or general network execution. Root owns separate review/integration.
