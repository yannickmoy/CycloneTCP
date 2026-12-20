# Replay with CVC5 and intermediate assertions

The replay accounts for **6,613 production function definitions**. **221 have accepted conditional proofs across the documented profiles; 6,392 remain unresolved.** All 282 IPv4/IPv6 functions were attempted individually, followed by the remaining directories. A separate core replay attempted all 395 core functions individually. Other directories use translation-unit batches where prerequisites permit.

Accepted proofs: **78 IPv4/IPv6**, **138 core**, and **5 HTTP utility functions**. The profiles are separate; these counts do not establish a composed whole-stack theorem. The main run covers 466 translation units containing functions; 13 other C units contain no inventoried function definitions.

## Successful proof checkpoints

No executable code or preconditions were changed for this replay. The previously approved six core fixes and IPv4 prefix fix remain applied. Every new assertion is itself a checked proof obligation; no axioms or admitted goals were introduced.

| Function | Change | Final obligations |
|---|---|---:|
| `ipv6GetCommonPrefixLength` | Eight separate shift-case assertions; direct SMT strategy | 104 |
| `ipv6GenerateLinkLocalAddr` | Preserved the user's two initialization assertions | 26 |
| `ndpGetOption` | Header bounds, initialized bytes, and field-address equality | 40 |
| `ndpCheckOptions` | Header bounds, initialized bytes, and field-address equality | 26 |
| `macAddrToEui64` | Initialization checkpoints across byte writes | 43 |

The NDP assertions expose `i + sizeof(NdpOption) <= length`, initialization of `options[i]` and `options[i+1]`, and the equality between the length-field address and the second header byte. The MAC conversion checkpoints preserve both the initialized input and the first output byte until its final XOR. These facts follow from the existing contracts and stores.

For the common-prefix shift, a single conjunction of eight cases still left a goal unresolved. Eight separate implications for `j == 0` through `j == 7`, followed by the user's existing bound assertion, pass with the `SMT` strategy. The previous `CoreShift` tactic is no longer selected for that function. Both user assertions before the shift and both user assertions in the link-local helper are preserved. [Probe records](replay-assertions-investigation.json) distinguish exploratory copies from accepted final certificates.

The main IP run accepts 76 functions; 2 more pass in explicitly recorded retries with a 15-second top-level prover budget and 180-second function limit. The embedded strategy fallback retains its five-second budget. `ipv4MapMulticastAddrToMac` and `ipv6GenerateLinkLocalAddr` are sensitive to these limits: both passed the initial smaller run, failed one goal in the full run, and passed the extended retry. The full run and extended retries use identical frozen production/proof inputs. Original failures are retained; they are not overwritten.

## Provers and validation

Fresh WP runs use per-run Why3 configurations and select `tip,alt-ergo,z3,cvc5`. The shared SMT strategies include Alt-Ergo, Z3 and CVC5 in that order; top-level WP attempts may overlap. Versions: Frama-C 33.0, Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3, CVC5 1.2.1. [CVC5 setup](../CVC5.md) describes the local installation. A proof improvement in this report is not, by itself, evidence that CVC5 was the successful solver.

All **82 infrastructure tests pass**. All 19 core and 23 IPv4/IPv6 units pass native syntax, Frama-C parsing and byte-identical native preprocessing against the approved executable baseline. All 395 core and 282 IPv4/IPv6 definitions are present in their selected profiles. The native IPv4-prefix regression passes lengths 0–33 and SIZE_MAX; the temporary unfixed copy reproduces the signed-shift failures.

Accepted IPv4/IPv6 reports contain 1,495 WP obligations, including 858 RTE subgoals. Core: 3,572 WP obligations (2,223 RTE), plus 154 harness-scoped Eva target properties (125 RTE). HTTP: 3,152 WP obligations (533 RTE), including auxiliary string checks. These are different scopes and counting units.

## Outcomes and remaining limits

| Outcome | Whole-codebase run | IPv4/IPv6 subset | Separate core run |
|---|---:|---:|---:|
| `blocked` | 3466 | 159 | 189 |
| `configuration_excluded` | 8 | 0 | 0 |
| `invalid_report` | 1 | 1 | 14 |
| `native_compile_error` | 2953 | 0 | 0 |
| `proved` | 76 | 76 | 138 |
| `unproved` | 4 | 4 | 5 |
| `wall_timeout` | 105 | 42 | 49 |

The whole-codebase columns retain the main profile's outcomes. Additional core/HTTP proofs are counted separately and identified per function; they do not overwrite failed batches. `blocked`, `unproved`, timeouts and invalid reports are unresolved outcomes, not confirmed implementation defects.

The two reviewed IPv6 getters (`ipv6GetAnycastAddr`, `ipv6GetDnsServer`) can discharge their reported goals but emit additional memory-model separation hypotheses; the strict acceptance gate rejects them. `ipv6CompPrefix` encounters unsupported allocation/initialization/danglingness modeling through the library comparison contract. `ipv6SetPrefix` still reaches the function limit, including a 180-second retry; it has no completed proof certificate. Their final outcomes and exact diagnostics are retained in the records. Increasing a timeout or adding an assertion alone does not remove a model limitation.

The HTTP runner reports six utility functions valid, but the additional strict warning check rejects `httpEncodeHexString` for memory-model hypotheses. It is not counted as accepted. Elsewhere, missing external headers/SDKs, unknown callees, missing callee frames/contracts, unsupported models and loop/memory reasoning prevent broader acceptance. A failed translation-unit batch is shared evidence, not an independent diagnosis of every member.

The fixed profiles use x86_64 and the real no-RTOS dependency bodies. Results assume each function's documented object validity, initialization, bounds and separation. Callers establishing these preconditions are not proved globally. Trace-disabled bodies, optional feature choices, unsupported alignment/indirect-call checks, concurrency and hardware behavior retain the limitations in [README.md](README.md). Historical coverage files retain their original source hashes and counts.

## Replay

From the CycloneTCP directory, with the pinned sibling Common checkout and tools from [README.md](README.md):

```sh
python3 -m unittest discover -s proof/frama-c -p 'test_*.py'
python3 -m unittest discover -s proof/frama-c/tcp -p 'test_*.py'
python3 -m unittest discover -s proof/frama-c/core -p 'test_*.py'
python3 -m unittest discover -s proof/frama-c/codebase -p 'test_*.py'
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase \
  --out proof/frama-c/codebase/out-replay-assertions-all --jobs 2 \
  --wall-timeout 60 --diagnostic-wall-timeout 15 --timeout 5
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv4 ipv6 \
  --functions ipv4MapMulticastAddrToMac ipv6SetPrefix \
  --out proof/frama-c/codebase/out-replay-assertions-ip-retry --jobs 1 \
  --wall-timeout 180 --timeout 15
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6GenerateLinkLocalAddr \
  --out proof/frama-c/codebase/out-replay-assertions-ip-retry2 --jobs 1 \
  --wall-timeout 180 --timeout 15
python3 proof/frama-c/core/verify_core.py --retry-all \
  --out proof/frama-c/codebase/out-replay-assertions-core --jobs 2 --wall-timeout 60
python3 proof/frama-c/core/check_profile.py \
  --out proof/frama-c/codebase/out-replay-assertions-core-profile
python3 proof/frama-c/verify.py --out proof/frama-c/codebase/out-replay-assertions-http
python3 proof/frama-c/codebase/reproduce_prefix.py \
  --out proof/frama-c/codebase/out-replay-assertions-prefix-native
```

Exit 1 is expected for incomplete full-codebase/core coverage. Use a fresh output directory to preserve an earlier local run. Generated logs, sessions, configurations and reports remain ignored; curated JSON records below are intentional versionable evidence.

For a quick replay of the four IPv6 functions with successful checkpoints:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6GetCommonPrefixLength ipv6GenerateLinkLocalAddr ndpGetOption ndpCheckOptions \
  --out proof/frama-c/codebase/out-assertions-selected --jobs 1 --wall-timeout 180 --timeout 15
python3 proof/frama-c/core/verify_core.py --functions macAddrToEui64 \
  --out proof/frama-c/codebase/out-assertions-mac --jobs 1 --wall-timeout 60
```

The core runner retains its full-core exit-status convention even for a passing subset; inspect the selected result in its summary.

Open a final-run target in the same GUI setting:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-replay-assertions-all/ipv6__ipv6_misc.c/ipv6GetCommonPrefixLength/command.txt
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-replay-assertions-core/macAddrToEui64/command.txt
```

The launcher creates separate GUI outputs. Every attempted function or batch has its own saved command; [the per-function coverage](replay-assertions-coverage.json) gives the attempt path. [Recorded results](replay-assertions-results.json) bind source, configuration, Common, reports and logs to hashes. [The inventory](replay-assertions-inventory.json) preserves all function identities for this replay.
