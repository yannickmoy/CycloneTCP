# IP string parser handoff

General guarded IP-string parsing candidate preserves delimiter-free unused output, colon-before-dot selection, selected length writes before helpers, malformed inputs and partial IPv4 writes. Matched target C/H nine requirements and three behaviors; selected output validity and source separation are explicit ordinary helper-compatible scope, not the maximal set of safe C executions. No output initialization is assumed at entry. Actual parser/endian/getHostByName bodies retained; existing IPv4 C-only versus bare-H helper requirements and all loop clauses unchanged. One target payload dependency correction includes retained old output bytes; no helper return/output-initialization bridge. Standard scanning/ctype, Typed unions and general caller gaps remain open.

Reviewed, accepted and certified are false. One target dependency-guarantee refinement; no production executable/model changes. Initial native evidence remains tied to initial annotations, not relabeled refined.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ip-string-address.json` SHA256 `9b780adf813935af1319b916aab9e06b8ca86a078b7df22823d949700bcbebf0`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-ip-string-address.patch` SHA256 `26584485589316ca61f49650c1a706f78f5b9e80a2288d761a017dc5bba98dec`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-original | True | 6 / 17 | 1 / 5 |
| pilot/wp-scoped | True | 73 / 76 | 4 / 5 |
| pilot/wp-false | True | 73 / 77 | 4 / 5 |
| pilot/wp-missing_init | True | 71 / 76 | 4 / 5 |
| pilot/wp-missing_valid | True | 72 / 76 | 4 / 5 |
| pilot/wp-missing_dest | True | 68 / 76 | 1 / 5 |
| pilot/wp-missing_length_sep | True | 73 / 76 | 4 / 5 |
| pilot/wp-missing_payload_sep | True | 71 / 76 | 4 / 5 |
| pilot/wp-behavior-ipv4 | True | 18 / 19 | 0 / 0 |
| pilot/wp-behavior-ipv6 | True | 19 / 19 | 0 / 0 |
| pilot/wp-behavior-invalid | True | 18 / 18 | 0 / 0 |
| pilot/wp-target-posts | True | 4 / 6 | 0 / 0 |
| pilot/wp-target-frames | True | 51 / 51 | 0 / 0 |
| pilot/wp-target-rte | True | 4 / 5 | 4 / 5 |
| pilot/wp-target-requirements | True | 10 / 10 | 0 / 0 |
| pilot/wp-helper-ipv4StringToAddr | True | 64 / 71 | 28 / 32 |
| pilot/wp-helper-ipv6StringToAddr | True | 211 / 218 | 70 / 74 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-caller-original | True | 19 / 23 | 14 / 16 |
| pilot/wp-caller-scoped | True | 21 / 32 | 14 / 16 |
| pilot/wp-caller-original-requirements | True | 3 / 5 | 0 / 0 |
| pilot/wp-caller-scoped-requirements | True | 5 / 14 | 0 / 0 |
| pilot/wp-fixture-emptyNull | True | 12 / 12 | 0 / 0 |
| pilot/wp-fixture-v4Zero | True | 13 / 14 | 0 / 0 |
| pilot/wp-fixture-v4Partial | True | 14 / 15 | 0 / 0 |
| pilot/wp-fixture-v6Zero | True | 13 / 14 | 0 / 0 |
| pilot/wp-fixture-v6BadSparse | True | 12 / 13 | 0 / 0 |
| pilot/wp-fixture-hostNullEarly | True | 0 / 3 | 0 / 0 |
| combined/emptyNull-target | True | 38 / 38 | 0 / 0 |
| combined/emptyNull-caller | True | 2 / 2 | 0 / 0 |
| combined/invalidUntouched-target | True | 38 / 38 | 0 / 0 |
| combined/invalidUntouched-caller | True | 2 / 2 | 0 / 0 |
| combined/v4Zero-target | True | 38 / 38 | 0 / 0 |
| combined/v4Zero-caller | True | 2 / 2 | 0 / 0 |
| combined/v4Partial-target | True | 38 / 38 | 0 / 0 |
| combined/v4Partial-caller | True | 2 / 2 | 0 / 0 |
| combined/v6Zero-target | True | 39 / 39 | 0 / 0 |
| combined/v6Zero-caller | True | 2 / 3 | 0 / 0 |
| combined/v6BadSparse-target | True | 38 / 38 | 0 / 0 |
| combined/v6BadSparse-caller | True | 2 / 2 | 0 / 0 |
| final/wp-scoped | True | 73 / 76 | 4 / 5 |
| final/wp-false | True | 73 / 77 | 4 / 5 |
| final/wp-missing_init | True | 71 / 76 | 4 / 5 |
| final/wp-missing_valid | True | 72 / 76 | 4 / 5 |
| final/wp-missing_dest | True | 68 / 76 | 1 / 5 |
| final/wp-missing_length_sep | True | 73 / 76 | 4 / 5 |
| final/wp-missing_payload_sep | True | 71 / 76 | 4 / 5 |
| final/wp-behavior-ipv4 | True | 18 / 19 | 0 / 0 |
| final/wp-behavior-ipv6 | True | 19 / 19 | 0 / 0 |
| final/wp-behavior-invalid | True | 18 / 18 | 0 / 0 |
| final/wp-target-posts | True | 4 / 6 | 0 / 0 |
| final/wp-target-frames | True | 51 / 51 | 0 / 0 |
| final/wp-target-rte | True | 4 / 5 | 4 / 5 |
| final/wp-target-requirements | True | 10 / 10 | 0 / 0 |
| final/wp-helper-ipv4StringToAddr | True | 64 / 71 | 28 / 32 |
| final/wp-helper-ipv6StringToAddr | True | 211 / 218 | 70 / 74 |
| final/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| final/wp-caller-scoped | True | 21 / 32 | 14 / 16 |
| final/wp-caller-scoped-requirements | True | 5 / 14 | 0 / 0 |
| final/wp-fixture-emptyNull | True | 12 / 12 | 0 / 0 |
| final/wp-fixture-v4Zero | True | 13 / 14 | 0 / 0 |
| final/wp-fixture-v4Partial | True | 14 / 15 | 0 / 0 |
| final/wp-fixture-v6Zero | True | 13 / 14 | 0 / 0 |
| final/wp-fixture-v6BadSparse | True | 12 / 13 | 0 / 0 |
| final/wp-fixture-hostNullEarly | True | 0 / 3 | 0 / 0 |
| combined_final/emptyNull-target | True | 38 / 38 | 0 / 0 |
| combined_final/emptyNull-caller | True | 2 / 2 | 0 / 0 |
| combined_final/invalidUntouched-target | True | 38 / 38 | 0 / 0 |
| combined_final/invalidUntouched-caller | True | 2 / 2 | 0 / 0 |
| combined_final/v4Zero-target | True | 38 / 38 | 0 / 0 |
| combined_final/v4Zero-caller | True | 2 / 2 | 0 / 0 |
| combined_final/v4Partial-target | True | 38 / 38 | 0 / 0 |
| combined_final/v4Partial-caller | True | 2 / 2 | 0 / 0 |
| combined_final/v6Zero-target | True | 39 / 39 | 0 / 0 |
| combined_final/v6Zero-caller | True | 2 / 3 | 0 / 0 |
| combined_final/v6BadSparse-target | True | 38 / 38 | 0 / 0 |
| combined_final/v6BadSparse-caller | True | 2 / 2 | 0 / 0 |

Overlapping independent/selected/helper/caller/control/combined schedules are not an aggregate certificate. Inactive/dead/pruned From rows and missing/empty/failed reports remain nonpositive.

Captured policy31/feature15 passed. Counts: {'assets': 2560, 'raw': 1890, 'input_manifests': 24, 'reports': 77, 'prior_verified': 77561}.

Portable exact publication/replay paths: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-string-address/PUBLICATION_PLAN01.json`. Supply explicit fresh baseline, initial/refined setup, phase and plan paths to the read-only validator, with explicit path mapping for retained historical plans. Genuine solver/export variance is retained.

# Source-bound parser scope

The primary target is core/ip.c:ipStringToAddr:1, on the captured repaired source. This is functional return, frame, dependency and memory investigation only. All reviewed, accepted and certified flags remain false. No production executable, installed model, successful-provider or input-initialization bridge was introduced. The existing IPv6 fifth-hex-digit/trailing-colon repairs are historical source baseline, not new discoveries.

The matched private target C/H has nine requirements, three complete/disjoint behaviors and six posts. It first searches for colon, then dot. A delimiter-free string returns ERROR_FAILURE before using output, so NULL or otherwise unused output is retained. A selected conversion writes length before calling the actual parser; length persists on error. Selected length/payload writable storage and source separation are guarded by the actual family selection, with no output-entry initialization. This ordinary helper-compatible domain is narrower than all safe native executions: even an early malformed selected string has the existing helper's full selected-payload validity requirement. No API enforcement or necessity of separation for every safe alias is claimed.

IPv4 writes completed components immediately and may change all four payload bytes before rejecting extra components. IPv6 parses local words and writes payload only on success. One mapped refinement corrects only the two target payload From clauses to include their prior values. It changes the dependency guarantee without changing requirements, behavior assumptions, posts, helpers, loops or executable tokens. Initial and corrected report sets remain separate; initial native evidence is bound to the initial annotations. Original-view schedules were not rerun in the correction. Repeated helper/caller/control schedules use the corrected view, with actual solver outcomes reported separately.

Actual IPv4/IPv6 parser and endian bodies are included. The IPv4 header declaration is bare while its C definition has a valid initialized string, writable output, separation, termination and frame contract. That existing mismatch is preserved and its actual merged declarations/definitions are recorded. IPv6 retains its matched header/definition contract and success-only output initialization post. Existing helper loop/statement annotations are unchanged. Standard strchr/strncmp and ctype semantics remain library/model assumptions. No helper contract, loop proof or historical parser certificate is silently accepted as full closure. General target result-set, scalar-return initialization and IPv4 successful-output initialization obligations remain distinguishable from modular callee requirements and full helper RTE/frame/loop goals.

The actual getHostByName body is selected separately, with default-interface and DNS/mDNS/NBNS/LLMNR resolver bodies unresolved declarations. All four resolver features, dual IP and no-RTOS are measured in the captured profile; absent trace macros are not implicit zero definitions. Numeric finite fixtures may avoid interface fields and resolver fallbacks, but do not prove the ordinary general caller. BSD/FTP and other source occurrences are source-only context, not independently discharged caller obligations. No ordinary caller or network runtime evidence is claimed.

Eva evaluates actual source with existing helper contracts and reports byte/union initialization limitations. For a concrete legal IPv6 string, the strncmp model can retain both NO_ERROR and ERROR_INVALID_SYNTAX. A caller assertion may reject the error partition with an Invalid/stopping-propagation console message while its merged property remains Unknown and later assertions are Valid only on the surviving success partition. All those raw observations are retained. The target's own returned scalar identifier and explicit nonempty enum/number set are bound independently; an outer caller's later return cannot replace them. Unknown loop invariants, call requirements, runtime alarms and pruned paths keep false-control efficacy qualified. A retained object_pointer requirement can mask a missing-output-validity control, and unchanged actual-helper separation can prune a removed target-separation control.

Independent full target, behavior-selected, selected frame/RTE/call cuts, helper, ordinary caller, constructed fixture and negative schedules overlap and are not an aggregate proof partition. Combined schedules start from fresh source Eva and then WP without saved-state loading; inactive behavior and zero-RTE results do not replace independent target/runtime closure. Every completed schedule requires successful exit/no timeout and a real nonempty JSON export with strict Valid/passed agreement and unique goal/behavior plus function/property identities. Missing, empty or failed exports remain diagnostic. Physical seven-column property files preserve literal bytes, recognized continuation lines and duplicate multiplicity.

The initial native batch uses actual IP, IPv4, IPv6 and endian source units with no wrapper, delegate, excluded backend or successful substitute. Original/scoped plain and sanitized builds each observe 2048 IPv4 invocations, 2056 IPv6 invocations, 30 malformed strings, three read-only inputs, two delimiter-free NULL outputs and two live alias cases. Counts are invocations, not distinct addresses. Independent bounded decimal-token and split/compressed hex-group oracles check return values, exact partial writes and byte/canary preservation. Output begins as initialized poison, so native byte checks do not replace genuinely sparse Eva initialization. The measured locale is C, not a locale-general theorem.

The two live aliases separately expose length-store input clobber and payload-store input clobber; these are captured compiler/ABI observations outside the explicitly separated ordinary conversion scope, not portable effective-type/provenance theorems or new valid-input defects. Negative return/length/input-preservation assertions are separate from NULL, unterminated, short, read-only and freed-storage controls. All 24 controls have actual abort logs, exact first diagnostic/frame, source hash/line and geometry. Unterminated one-byte input reaches osStrncmp: the ASan interceptor reports READ2 at first poisoned offset1, while the actual input begins at offset0 with comparison count2; address+width is not the operation end. Short/freed output faults are actual length WRITE8 at offset0 in one-byte/freed24-byte storage. NULL diagnostics and read-only WRITE SEGV do not report an access width; none is inferred. Runtime library module offsets and project callsites do not prove exhaustive libc/runtime identity.

Every substantive phase captures project/dependency/header/config/tool inputs and all 751 installed share files, with resolved executable identities and stable before/after hashes. Native uses 20 actual GCC-M sets before/after, ten source/preprocessing identity pairs, strict original/scoped builds and actual symbol bindings; it is not an exhaustive SDK/runtime source capture. The private diagnostic baseline explicitly selects Typed; prior predicate Bytes-baseline qualifications remain immutable in the inherited supplement. No Bytes model or saved-state reuse is used in this task.

Read-only expectation/validation/schema controls, captured policy31/feature15 tests, seal and postseal verification have distinct provenance. Synthetic reader controls are schema tests, not analyzer exports. Portable validation takes explicit baseline/setup/phase/plan paths and optional path mapping; genuine solver/export variance is retained rather than replaced by historical outcomes. Prior handoffs, failed readers and their capture qualifications remain source-bound and immutable. No new production defect is claimed by this bounded parser investigation.

The dependency correction closes the selected payload From clause in the sparse malformed IPv6 context, while ordinary IPv4 payload From remains Unknown for indirect dependencies and legal IPv6 payload/result dependencies remain Unknown under the string model. Raw callwise dependencies distinguish input-byte control dependencies, direct digit data and retained SELF bytes. These outcomes do not justify aggregate current-candidate dependency closure or another input initialization assumption; the remaining gaps are retained after this one refinement.

One read-only final-map preparation assertion initially expected the source spelling ipAddr->ipv4Addr in Frama-C normalized output. The actual anonymous-union path was preserved; a fresh producer accepts that normalized spelling explicitly. The failed producer/log and exact correction remain archived. No successful setup, substantive proof or native invocation was retried for this preparation-reader correction.

The proposed target annotation patch is scoped to the measured IPv4-enabled plus IPv6-enabled profile. Its family-specific clauses are not validated for disabled-family header layouts/configurations. The unchanged-project policy/feature suites are separate tooling/configuration checks, not a proof or parse guarantee for this private candidate under every alternate feature configuration. A production annotation adoption would require its own feature-aware contract review and affected caller validation.

In frame records, the legacy own_exit_present field means only that a final-state log block was printed; it is not itself a reachable non-bottom-exit proof. The separate own_nonbottom_scalar_exit and source-bound returned-identifier details govern negative-control attribution. Nonterminating, Dead, Unknown and pruned observations remain explicitly available in raw states/rows.
