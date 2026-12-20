# HTTP utility runtime-error proof

Current runner defaults: `--string-model local-no-non-escaping --eva-before-wp`.
The [completed local-model/Eva replay](codebase/EVA_LOCAL_REPLAY.md) separates
independent full-contract WP results from generated-entry Eva/WP results. Use `--string-model standard
--no-eva-before-wp` to request historical settings.

The earlier [full replay with CVC5 and intermediate assertions](codebase/REPLAY_ASSERTIONS.md)
records the preceding coverage, remaining blockers, and CLI/GUI replay commands.

Current runners also use [CVC5 1.2.1](CVC5.md), including in tactic fallback
strategies. Follow that page to install it or regenerate GUI commands. Older
recorded results retain their original prover configurations.

To investigate a selected proof attempt interactively, use the
[frama-c-gui launcher and examples](GUI.md). It reuses the saved analysis settings
and writes GUI results separately from recorded proof evidence.

The latest [codebase continuation](codebase/README.md) inventories the complete
repository, adds IPv4/IPv6 contracts and records codebase-wide attempts. It also
replays prior targets under their recorded profiles. Coverage remains incomplete;
see its current report before interpreting the historical records below.

The [core continuation](core/README.md) inventories all 395 core functions under
a feature-enabled profile and records conditional proofs and unresolved results.
The complete core proof remains unfinished; confirmed defects and suggested
implementation changes are documented there.

The [TCP continuation](tcp/README.md) covers six additional core helpers using
WP and Eva. Its configuration and records are separate. The shared runner's
source-integrity check permits annotation-only changes and the six explicitly
authorized core fixes pinned in `core/implementation-fixes.patch`, while rejecting
unrelated executable changes. HTTP implementations are unchanged. The historical HTTP
record retains the hash of the runner used for that run; HTTP source/configuration
and proof commands are unchanged by this continuation.

This contains a modular Frama-C WP/RTE proof for all six functions in
`http/http_common.c`.
It is **not a proof of the complete CycloneTCP stack or its callers**. The C
implementation is unchanged: only ACSL comments are added to the existing
`.c` and `.h` files. Proof infrastructure lives in this directory.

## Revisions and tools

- CycloneTCP: `28b61194d167b9abc157fdcb62e0adb4c5b36db5` (version 2.6.8).
- Oryx Common: `83ff49c7ae34bc1a55aaec05e77e764015a0ace9`.
- Frama-C: 33.0 (Arsenic), including WP and RTE.
- Alt-Ergo: 2.4.3; Z3: 4.13.3; CVC5: 1.2.1; Why3: 1.8.2.
- Target: Frama-C `x86_64`, GCC configuration, C11, 8-bit bytes, 32-bit `int`.
- The OS configuration uses `USE_NO_RTOS`; networking features are disabled
  in the proof configuration. All six HTTP utility bodies are unconditional
  and remain present. Real CycloneTCP and Common headers are parsed; there
  are no replacement network types or extracted/reimplemented utility bodies.

## Replay

Place the two repositories next to each other. From the directory containing
CycloneTCP, obtain the pinned header dependency if it is not already present:

```sh
git clone https://github.com/Oryx-Embedded/Common.git Common
git -C Common checkout 83ff49c7ae34bc1a55aaec05e77e764015a0ace9
cd CycloneTCP
python3 proof/frama-c/verify.py
```

Install missing provers with `opam install alt-ergo.2.4.3` and a Z3 4.13.3
installation. In this workspace, Z3 was installed without system changes:

```sh
python3 -m pip install --target ../.proof-tools z3-solver==4.13.3.0
```

The runner finds that local Z3 installation and the default OPAM switch. It
creates its own Why3 configuration and does not change `~/.why3.conf`.
`--common PATH` selects another checkout. `--functions NAME ...` selects a
subset; the final summary explicitly records whether the whole module was
selected. `--timeout 30` increases the initial prover time allowance; the fallback
tactic strategy uses five seconds per prover attempt. These limits do not
bound Frama-C's internal processing or the whole run. The parser can take
tens of minutes and may remain quiet after reporting the scheduled goals.

Every run produces per-function commands, logs, machine-readable WP reports,
and a source-hashed summary under `proof/frama-c/out/`. Proof caching is
disabled. The script rejects unproved/unknown goals, missing functions, empty
reports, missing RTE obligations, and executable-token changes. Frama-C's own
zero exit status is **not** treated as evidence that every goal was proved.
For the parser, the runner retries the standard string-validity preconditions
with Z3 and a minimum 30-second allowance if the initial run leaves obligations
unproved. It keeps both the complete `*.initial.json` report and the
`*.retry.json` report. A retry can replace only an obligation with an identical
ID, property, function, source file and line; every other obligation is retained
and must still be proved. The C program, assumptions and WP generation options
are unchanged during this retry. Source hashes are checked again afterwards.

The saved `*.command.txt` files give the full command for manual replay.
Run these commands from the CycloneTCP root. To inspect obligations in the GUI,
replace the initial `frama-c` executable with `frama-c-gui` in a saved command.
Run `python3 -B proof/frama-c/test_verify.py` to check the report acceptance
logic. Optional `--smoke` tests search for contradictory assumptions; surviving
these tests is a diagnostic, not a proof of consistency. Smoke verdicts marked
`timeout` with `passed: true` mean the contradiction search did not succeed.

## Recorded coverage

All obligations in the table were discharged on the source hashes recorded in
`recorded-results.json`. The record combines per-function runs on identical
sources. The parser's full initial run proved 2,502 of 2,507 obligations; the
five remaining standard-library preconditions were proved by the targeted Z3
retry. The runner's actual retry/merge step was executed on those reports.
No other obligation was removed or accepted without proof.

| Function | Proved obligations | Included RTE subgoals |
| --- | ---: | ---: |
| `httpCheckCharset` | 470 | 94 |
| `httpParseParam` | 2507 | 365 |
| `httpCompareParamName` | 48 | 21 |
| `httpCompareParamValue` | 48 | 21 |
| `httpCopyParamValue` | 47 | 20 |
| `httpEncodeHexString` | 44 | 28 |
| Proof-only `strlen` | 16 | 6 |

The `strlen` model is checked independently in both comparison-helper runs;
it is listed once above. Branch splitting means these are proof subgoals, not
counts of distinct source statements. The report-gate suite passed 15 tests.
GCC C11 syntax checks passed, and the preprocessed production code is
byte-identical to the pinned upstream code.

## What the proof means

Each function is verified for arbitrary arguments satisfying its header
contract, not just fixed test inputs. Callers must still establish those
preconditions. In particular:

| Function | Caller obligations |
| --- | --- |
| `httpCheckCharset` | `length` initialized readable bytes; no terminator required. |
| `httpParseParam` | Valid output objects, a terminated initialized input string, pointer-difference representability, a separate input allocation, and nonoverlapping output objects. Null argument error paths are specified separately. |
| `httpCompareParamName` / `httpCompareParamValue` | Initialized `HttpParam`, a terminated initialized comparison string, and a null or live parameter slice satisfying the bounded string predicate. |
| `httpCopyParamValue` | Space for `maxLen + 1` characters, initialized readable source bytes up to the copied length, a live source pointer even for zero bytes, and nonoverlapping source/destination regions. |
| `httpEncodeHexString` | Initialized readable input, `2 * inputLen + 1` writable output bytes, and the signed-index length bound in the contract. |

WP checks the contracts, frame conditions, loop invariants and variants,
plus RTE guards for memory accesses, array indices, signed arithmetic,
shifts, pointer creation and selected initialization checks. Defined unsigned
wraparound and implementation-defined signed conversion are not reported as
undefined behavior: see the encoder limitation below. The proof does not
establish full HTTP/RFC functional correctness, thread safety, allocator
behavior, protocol security, or hardware-specific behavior.

The default WP typed memory model is used. It emits separation hypotheses
between the private static hex table and the encoder arguments. The table's
address is not exported, and output cannot validly designate its const storage.
These hypotheses remain visible in the proof logs; they are not suppressed.
The proof assumes the model's treatment of signed/unsigned character accesses.

WP reports unsupported alignment and indirect-function-pointer guards. There
are no indirect calls or packed-data dereferences in these selected functions;
valid typed object arguments remain a caller obligation. It also reports
standard-library default termination/exit clauses: these are part of the
trusted library boundary, not verified system-libc implementations. WP also
warns that the parser's pointer assignment lacks a `\from` dependency clause.
Its write footprint is checked; precise dependency information for future
caller proofs is outside this patch.

## Standard library and proof support

`memcpy`, `strchr`, character classification and `strncasecmp` use the bundled
Frama-C libc specifications. Their implementations are outside the proof.
The proof configuration explicitly includes `strings.h` to attach the
standard `strncasecmp` contract to the Common declaration.

`strlen.c` is the standard implementation from Frama-C 33.0, with loop
annotations added. WP verifies it and inlines it into the comparison helpers.
This addresses an initialization-proof gap for the return of a bodyless
`strlen` in this version. It is a **proof-only model**, never a replacement
for the project's runtime libc. Its equivalence to the bundled logical
length contract is checked as part of replay. WP also warns that the statement
specification generated by inlining is skipped. The inlined implementation's
loop obligations and runtime-error guards, and the standalone implementation's
function contract, are checked; the skipped statement specification is not
counted as a proved obligation. The copied library model is distributed under
LGPL-2.1; see `COPYING.LGPL-2.1`.

`strategies.c` uses only WP's built-in tactics and SMT provers. In particular,
the hex index proof converts bit masks to modulo bounds. It contains no
user axioms, admitted lemmas, or assumed assertions. Literal contents are
included explicitly with `-wp-literals`. The parser uses `-wp-no-pruning` to
avoid expensive internal simplification. Branches are split into separate
goals to keep the state-machine obligations manageable for SMT provers.

## Implementation constraints and suggested follow-up changes

No executable changes below have been applied.

1. **Hex encoder signed indices.** `inputLen` is a `size_t`, but the loop index
   is `int_t`, and `i * 2 + 1` is signed arithmetic. Large buffers cannot be
   covered without a length restriction. For example, with 32-bit `int`,
   `inputLen = 1073741825` makes the first `i * 2` exceed `INT_MAX`, even if
   the buffers are sufficiently large. A proposed follow-up is a `size_t`
   backward index, decrementing before each access, with an explicit size
   bound for `2 * inputLen + 1`. For `inputLen == 0`, the existing initialization
   wraps unsigned subtraction and converts `SIZE_MAX` to `int_t`; the proof
   relies on the selected GCC/Frama-C machine semantics. A size_t reverse loop
   would also remove that implementation-defined conversion.

2. **Copy capacity includes an extra terminator byte.** The function always
   writes `value[n] = '\0'`, so a buffer with exactly `maxLen` bytes is not
   sufficient when `n == maxLen`. The contract makes the existing convention
   explicit. A follow-up should clarify the public parameter documentation,
   or change the API to accept the total capacity and reserve one byte.

3. **Empty values and `memcpy`.** `httpCopyParamValue` calls `memcpy` even for
   zero bytes. In C11, a null source is outside the library contract even for
   a zero-length copy. `httpParseParam` can produce a null value pointer with
   zero value length. Directly composing those operations requires either a
   nonnull empty source or a code change. Suggested follow-up: call `memcpy`
   only when `n > 0`. The current proof keeps the live-source precondition
   rather than silently relaxing libc semantics.

These are API/portability and proof-boundary observations. No end-to-end
reachable vulnerability is claimed; callers have not been audited.
