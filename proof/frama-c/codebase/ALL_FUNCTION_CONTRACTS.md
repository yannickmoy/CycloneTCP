# Contracts across the production source tree

The subsequent [targeted proof retry](TARGETED_CONTRACT_RETRY.md) found that
some generated open-ended byte frames parse successfully but are rejected by WP
at calls, notably when an output points to a local scalar (`Invalid infinite
range`). Those frames need refinement before wider proof attempts. The original
parsing results below remain valid; they did not establish WP usability.

Every one of the **6,613 inventoried function definitions** now has either an
existing contract or a new, unconditional ACSL candidate contract. Executable C
and pre-existing annotations are unchanged by this expansion. No opt-in macro is
required. External dependencies and proof harnesses are outside this inventory.

| Definition coverage | Functions |
|---|---:|
| Existing contracts preserved | 380 |
| New candidates with `assigns \nothing` | 483 |
| New candidates with parameter write frames | 230 |
| New partial contracts with unresolved write effects | 5,520 |
| **Total** | **6,613** |

The patch adds 6,233 definition contracts and 5,923 corresponding header
declaration contracts across 908 files. There are 466 C files containing
functions; the wider 479-file C inventory also includes data-only units.
[all-function-contracts.json](all-function-contracts.json) records each function's
category, direct obstacles, callees, source hashes and validation results.

**These are specification candidates, not 6,613 proofs.** The 5,520 partial
contracts deliberately do not invent a bounded `assigns` clause. This work adds
no accepted RTE proof certificates to the cumulative count. A caller proof that
uses a candidate callee contract remains conditional on that contract; proving
the caller does not verify the callee's implementation.

## How write effects are inferred

[add_contracts.py](add_contracts.py) analyzes C syntax trees and propagates direct
callee effects to a fixed point. It does not infer writes from pointer constness:
a mutable pointer used only for reading is excluded, while a write through a
cast of a `const` pointer is included. Writes to automatic local objects do not
escape. Existing contracts are preserved instead of replaced by generated ones.

For supported direct writes, source contracts retain fields such as
`context->randCallback`. Buffer writes and aliases into a parameter's allocation
use `((char *)parameter)[..]`: an overapproximation of that storage block, not a
buffer-length precondition. This does not cover allocations reached through
nested pointers. Header candidates use block frames for affected parameters,
because their structure definitions may be incomplete or feature-dependent at
the declaration. Frama-C may merge these wider header frames with source frames.

Unresolved globals, nested-pointer ownership, callbacks, unknown callees,
assembly, unsupported syntax and ambiguous aliases leave the write frame
unspecified. Reasons and callees are retained for subsequent manual refinement.
Whole blocks can be narrowed to fields or length ranges after reviewing the
layout, aliasing and applicable feature configuration.

The library boundary recognizes ordinary memory/string/ctype readers and the
destination effects of `memcpy`, `memmove`, `memset`, `strcpy`, `strncpy`, `strcat`
and `strncat`. Ordinary Common aliases are resolved; formatting, allocation and
OS callbacks are not assumed pure. Local definitions override library names.
Macro expansions containing writes, loops or unknown calls are not treated as
pure. This source-level pass is conservative within its supported subset, but
is **not a verified effect analysis**: external macro definitions, target-specific
extensions and arbitrary feature combinations still require review and proof.

## Termination, exits and missing effects

- `terminates \true` is proposed only for supported loop-free, acyclic call
  chains. Other new contracts use `terminates \false`, which provides **no
  termination guarantee**; it does not assert that the function diverges.
- `exits \false` is proposed where there is no known program-exit path and
  the call chain's control effects are understood. Otherwise `exits \true`
  imposes no restriction on program exit.
- An omitted `assigns` clause means unresolved effects, **not** `assigns \nothing`.
  Frama-C 33 does not accept `assigns \everything` here. The proof runners reject
  the diagnostic `Neither code nor explicit assigns`, so synthesized guesses
  cannot silently turn a partial declaration into an accepted proof.
- No new preconditions, postconditions, loop invariants or loop variants are
  fabricated by this pass. Those still require body-specific reasoning and
  caller validation. Existing requirements and loop annotations remain intact.

## Reproduce generation and validation

Run from the CycloneTCP root. The optional generator dependencies are isolated
from the proof toolchain:

```sh
python3 -m venv proof/frama-c/codebase/out-contract-tools/venv
proof/frama-c/codebase/out-contract-tools/venv/bin/pip install \
  -r proof/frama-c/codebase/contract_requirements.txt
proof/frama-c/codebase/out-contract-tools/venv/bin/python \
  -m unittest discover -s proof/frama-c/codebase -p test_add_contracts.py
proof/frama-c/codebase/out-contract-tools/venv/bin/python \
  proof/frama-c/codebase/add_contracts.py \
  --out proof/frama-c/codebase/out-contract-review
```

Without `--apply`, the generator writes only a manifest and proposed source
copies to the new output directory. With `--apply`, it checks that input bytes
have not changed and writes the candidates. It only seeds missing contracts;
it does not refresh existing contracts when a body changes. A rerun on this
annotated checkout should therefore produce no production edits. Output
directories must be new and are ignored by Git.

Native and Frama-C syntax checks can be repeated on selected files:

```sh
python3 proof/frama-c/codebase/check_compile_env.py --frama-c \
  --files core/socket_misc.c ipv4/ipv4.c ipv6/ipv6.c \
          lldp/lldp_tlv.c snmp/snmp_agent.c \
  --out proof/frama-c/codebase/out-contract-parse-review --jobs 3
```

These use the existing per-file feature profiles, x86_64 machine description and
local string model without `non_escaping`. Parsing is not a proof, and a host
syntax check is not hardware-target validation. The
[GUI launcher](../GUI.md) and [codebase runner](README.md) remain the entry points
for Eva+WP investigation and actual RTE proofs.

The 55 additional SDK profiles were retested with current source/configuration
hashes in [all-function-sdk-profiles.json](all-function-sdk-profiles.json).
For example, using the previously downloaded vendor headers:

```sh
python3 proof/frama-c/codebase/replay_sdk_profile.py \
  drivers/mac/stm32f4xx_eth_driver.c \
  --manifest proof/frama-c/codebase/all-function-sdk-profiles.json \
  --sdk-root proof/frama-c/codebase/out-dependency-search/sdks \
  --out proof/frama-c/codebase/out-contract-sdk-review --parse
```

On a new checkout, use `--fetch` and omit `--sdk-root` to download the pinned
dependencies. The older SDK manifest is retained as historical evidence.

The validation record distinguishes the generic profile, the additional pinned
SDK profiles, selected frame-only WP diagnostics and full RTE regression proofs.
Raw configurations, commands, logs and reports are retained locally under
`out-contract-*`, `out-all-contracts-http-final` and
`../core/out-all-contracts-final`; they are not files to commit.

## Validation results

- All 970 production C/header files are byte-identical to their pre-expansion
  state after removing only the uniquely marked new comments. The existing
  upstream-plus-authorized-fixes executable-token check also passes.
- A second generator pass recognizes contracts on all 6,613 definitions and
  proposes **zero edits**. The inference tests pass **21/21**; the existing report
  and process acceptance tests pass **15/15** and **6/6**.
- The generic profiles compile and parse **325 units**. The additional pinned
  SDK profiles compile and parse **55 more**, for **380 units containing 5,311
  inventoried definitions**. Eight definitions are excluded by the generic
  feature profiles. The other **86 units / 1,302 definitions** retain missing
  compilation prerequisites. There are **no remaining annotation parse errors**
  in the successfully compiled profiles. This does not cover every feature
  combination or establish a target-specific ABI proof.
- The existing independent RTE proofs pass again: `socketGetEvents` **16/16**,
  `socketUnregisterEvents` **12/12**, and `httpCheckCharset` **470/470**. Eva runs
  first for diagnostics; these WP results do not depend on importing its state.
- A separate six-function frame/exit/termination diagnostic, using WP's Bytes
  model and Qed, proves **33/36 goals**. `coapClientCheckSequenceNumber`,
  `httpClientRegisterRandCallback` and `httpClientSetAllowedAuthModes` close their
  selected goals. One frame goal each remains for `nicGetSwitchPort`,
  `nicGetVlanId` and `nicIsParentInterface`. These diagnostics omit RTE checks and
  are not counted as new function proofs.

The first parsing pass exposed incomplete-structure and feature-dependent-field
references in generated headers. Widening header frames to the affected
parameter blocks resolved them; the full generic sweep was then rerun. The
proof runner's baseline comparison also now preserves non-UTF-8 bytes in legacy
driver comments instead of rejecting those files during decoding.
