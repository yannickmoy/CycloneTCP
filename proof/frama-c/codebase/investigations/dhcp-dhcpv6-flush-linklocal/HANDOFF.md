# DHCPv6 FlushAddrList / GenerateLinkLocalAddr — qualified investigation

Reviewed/accepted/certified: **false**. Functional memory, return/termination, address effects, frames and dependencies only. No full target/helper/caller certificate is asserted.

Flush iterates the measured two client entries. For each nonzero valid lifetime it calls actual ipv6RemoveAddr with the live interface and entry address, then clears the client lifetime. Allinactive calls leave interface/address fields unused and permit readonly storage. Compared client address bytes are required only when at least one interface lifetime is nonzero. The candidate retains general active paths with unresolved deeper helper, alias and reread obligations; it is not a safe full API domain. Entry initialization of both client and all three reached interface lifetimes is conservative when earlier helper execution exits.

GenerateLinkLocalAddr caches the interface, reads the first entry state, and reads permanent only if the state is not INVALID. Noninvalid permanent entries return NO_ERROR without writes, EUI64/DAD/network reads or clock sampling. Other paths call the actual EUI64 formatter, select DAD state and call real ipv6SetAddr. Guarded candidate requirements preserve readonly/sparse manual returns; generated output/old-address/network requirements remain stronger than some exiting paths and insufficient for arbitrary parent/driver/backend/lifetime behavior. No blanket separation or callback preservation is assumed.

## Evidence

5 stable inner/SDK captures, each with 751 installed files and 32,376 SDK files. Original15s diagnostic baseline has noSDKfingerprint. 22 complete nonempty WP exports, 5 incomplete attempts, 7/7 Eva completions, 90 actual argv, and 29 literal seven-column CSVs/56612 rows. The complete-export count includes 1 historical misconfigured control export(s), retained as nonpositive; 21 complete exports use the intended stage configuration. Exact goal/behavior/function/property identities, remaining obligations and warning blocks are retained.

| Phase / schedule | Valid / exported |
|---|---|
| proof-01/dhcpv6ClientFlushAddrList-original | 10/23 |
| proof-01/dhcpv6ClientGenerateLinkLocalAddr-original | 18/35 |
| proof-01/dhcpv6ClientFlushAddrList-scoped | 23/38 |
| proof-01/dhcpv6ClientGenerateLinkLocalAddr-scoped | 76/81 |
| proof-01/helper-remove | 25/37 |
| proof-01/helper-set | No successful nonempty export |
| proof-01/helper-local | 32/34 |
| proof-01/helper-nic | 61/61 |
| proof-01/helper-getter | 22/34 |
| proof-01/helper-lock | 9/11 |
| proof-01/false-target | 99/125 |
| proof-01/missing | No successful nonempty export |
| proof-01/proofFlushEmpty-modular | 13/16 |
| proof-01/proofFlushInactiveInterface-modular | 10/17 |
| proof-01/proofFlushMutable-modular | No successful nonempty export |
| proof-01/proofLinkManual-modular | 19/21 |
| proof-01/proofLinkGenerated-modular | No successful nonempty export |
| proof-01/proofAdvertise-modular | 12/19 |
| proof-01/proofLinkEvent-modular | 14/20 |
| proof-01/proofFlushEmpty-combined | 40/42 |
| proof-01/proofFlushInactiveInterface-combined | 42/48 |
| proof-01/proofFlushMutable-combined | No successful nonempty export |
| proof-01/proofLinkManual-combined | 51/51 |
| proof-01/proofLinkGenerated-combined | 58/61 |
| proof-01/proofAdvertise-combined | 18/25 |
| proof-01/proofLinkEvent-combined | 60/65 |
| control-01/false-target | 0/6 |

Sparse FlushInactiveInterface leaves the client address bytes uninitialized while all interface lifetimes are zero. Actual helper execution does not read those bytes, but the inherited helper contract requires them and Eva reports the call invalid. Later Dead properties are not caller coverage. No unused initialization was added. Manual LinkLocal returns NO_ERROR in the finite Eva context; its from-nothing clause is separately checked against indirect pointer dependencies. Unknown From or helper requirements are not discharged by WP/native success.

Typed union/Hoare warnings, unsupported memcmp logic, skipped checks and inherited public/private/definition contracts qualify affected counts. The actual ComputeSolicitedNodeAddr body is present and reached in native abort prefixes, but is not selected for an independent helper proof or explicit Eva RTE-chain coverage. Selected IA parser/Add/Remove bodies do not imply IA_NA path coverage in the no-IA ordinary Advertise fixture. Body presence, zero goals and automatic console categories are never certificate substitutes.

## Native and actual callers

Both views retain original executable bodies with two disclosed target entry counters. The result verifies actual observed counts, symbols, libc linkage, statuses and frames against the pinned plan. Flush matrices cover active/inactive/duplicate matches and permanent interface entries. LinkLocal matrices cover manual/generated paths, all source enum cases plus an arbitrary enum, extreme DAD counts, initialized old addresses and actual volatile clock samples. Readonly and sparse cases are separate. No clock equality theorem follows from finite single-thread observations.

Source review also finds Start calling Flush and, on link-up, GenerateLinkLocalAddr before UDP registration, and StateInit calling Flush after running/link/preferred-state guards. Those additional complete source files are archived from the captured input hashes; their runtime paths, RNG wrapper/state/UDP effects and propagation of new requirements are not validated in this fixed batch.

The actual Advertise body calls Flush after client/server/status/preference guards and the parse callback. Finite callbacks mutate the cached server-ID payload or the context preference, with live mutation reflected in the oracle. Packets have no IA_NA and retransmitCount prevents later state change. Actual LinkChangeEvent fixtures cover running/link/DNS/state combinations; a callback can replace interface/netContext and state after earlier DNS/address work. Full original and replacement object frames are checked, including the lock pointer reread. These finite callbacks do not establish arbitrary callback ownership/lifetime or ordinary-parser closure.

Candidate-only controls distinguish excluded NULL/readonly inputs, admitted NULL-network Flush and invalid-driver LinkLocal domain holes, named abort-only multicast join/leave prefixes, and deliberately false manual/generated functional oracles. Each sanitizer observation is bound to the actual first fault/frame/source/line/hash and available width/region. Abort-only backends supply no success or normal-return guarantee. Native outcomes do not establish external reachability or general API behavior.

## Provenance and remaining scope

Complete selected C/H copies, annotation-only patches, matched target contracts, inherited merged boundaries and source-order/extraction checks are archived. Whole-source/native compiled token identity uses a string/comment-aware tokenizer; byte equality is a separate recorded property. Original helper bodies, statement annotations, volatile clock and source globals are unchanged. No successful provider or initialization bridge was invented.

The initial false-target command put -wp-prop before -then. It triggered an extra default/cache WP stage, then the configured target stage; the historical attempt is retained as misconfigured/nonpositive. A fresh control-only command moves the property selector into the explicit Typed/RTE/par1/timeout1/cacheNone stage. No source, contract, domain or native fixture changed, and the property-only export is not full RTE coverage.

The machine result records the exact refinement decision, all failures, From/Dead rows, model warnings and first31 policy plus15 feature tests after captures close. Prior sealed packages are rehashed unchanged. The portable read-only validator uses explicit baseline/phase/SDK paths and allows solver-result variance without altering schedule identities. Fixed120s wall/1s prover/one analyzer limits remain. Main integration and acceptance are separate; no new confirmed production defect is asserted. The unrelated Stop repair remains queued for coordinator integration and the non-Ethernet DUID compile candidate remains source-only.
