# LEANin report: `core/bsd_socket_misc.c`

Runtime safety and termination of the 8 functions, run on 2027-01-01.

**Result: Eva+WP closes all 8 functions in the stated context. WP alone closes 7;
`socketCmsgNextHdr` keeps one open goal. No C change was needed.**

## Scope

| Item | Value |
| --- | --- |
| Target | `core/bsd_socket_misc.c`, unchanged (sha256 `6754382d9fab…`, equal to the reserved baseline) |
| Profile | `x86_64`, GCC 14, `__linux__`/`__FreeBSD__` undefined, default empty `BSD_SOCKET_SET_ERRNO`, `FD_SETSIZE` 8 |
| Tools | Frama-C 33.0 (Arsenic), Alt-Ergo 2.4.3, Z3 4.13.3, CVC5 1.2.1 |
| Properties | RTE checks incl. initialization and invalid pointers, contracts, termination |
| Evidence | `../out-bsd-socket-misc/final/` (git-ignored; regenerate with the command below) |

## Final counts

`E` = Eva+WP in the context of `../contexts/bsd_socket_misc.c`. `W` = WP alone, for all
callers that satisfy the contracts.

| Set | Count | Functions |
| --- | ---: | --- |
| `E` | 8 | all |
| `W` | 7 | all except `socketCmsgNextHdr` |
| `E ∩ W` | 7 | |
| `E ∪ W` | 8 | |
| `E \ W` | 1 | `socketCmsgNextHdr` |
| `W \ E` | 0 | |

`W` is relative to the checks WP 33 supports: it **skips `\aligned`**, so for the two
`Cmsg` functions alignment rests on Eva only.

## Eva+WP results

Eva and WP run in one process, so WP only handles what Eva left open. Totals: 103/103
(Bytes) and 101/101 (Typed), as printed by WP.

| Function | Model | WP goals | Status |
| --- | --- | ---: | --- |
| `socketCmsgFirstHdr` | Bytes | 15/15 | complete |
| `socketCmsgNextHdr` | Bytes | 84/84 | complete |
| `socketFdZero` | Typed | 1/1 | complete |
| `socketFdSet` | Typed | 15/15 | complete |
| `socketFdClr` | Typed | 13/13 | complete |
| `socketFdIsSet` | Typed | 13/13 | complete |
| `socketSetErrnoCode` | Typed | 3/3 | complete |
| `socketTranslateErrorCode` | Typed | 44/44 | complete |

Each model has its own process, so each process's table shows "Unknown" for a few
properties of the functions handled by the other one. They are all Valid in the process
responsible for them.

**Context bounds.** A 40-byte aligned control buffer with every buffer length, every
aligned position, `cmsg_len` from 0 to the total plus hostile values up to `SIZE_MAX`;
descriptor counts 0..8 with uninitialized tails; all error codes; NULL arguments. This is
a bounded context, not a proof for every buffer size.

## WP-only results

Totals: 209/210 (Bytes) and 242/242 (Typed), as printed by WP.

| Function | Model | WP goals | Status |
| --- | --- | ---: | --- |
| `socketCmsgFirstHdr` | Bytes | 31/31 | complete (alignment skipped) |
| `socketCmsgNextHdr` | Bytes | 174/175 | `progress` open (alignment skipped) |
| `socketFdZero` | Typed | 4/4 | complete |
| `socketFdSet` | Typed | 47/47 | complete |
| `socketFdClr` | Typed | 56/56 | complete |
| `socketFdIsSet` | Typed | 29/29 | complete |
| `socketSetErrnoCode` | Typed | 6/6 | complete |
| `socketTranslateErrorCode` | Typed | 88/88 | complete |

**The open goal.** `progress` states that a non-NULL result lies at least `cmsg_len` bytes
after the current header. It needs "rounding up to a multiple of 8 never decreases", over
64-bit masks. Solvers fail on the top two bits, also at 60 s. Outside Frama-C, Z3 and CVC5
both confirm the arithmetic for every 64-bit length (`../out-bsd-socket-misc/controls/bv.smt2`).
It is a functional property; the runtime checks of this function are all proved.

**Lemmas.** `aligned_offset` uses `cmsg_mask_aligned`. `-wp-fct` does not schedule lemmas, so
a separate `lemmas` stage proves it and its helper: 2/2. An intermediate run had relied on
this lemma unproved; the final run does not.

## Replay

From the `CycloneTCP` root. The solvers must be on `PATH`, otherwise WP stops with
"Unknown prover".

```sh
export PATH=/home/moy/framac_by_llm_project/.proof-tools/bin:$PATH
# everything, about 5 minutes; the output directory must not exist
python3 -B proof/frama-c/codebase/bsd-socket-misc/verify.py --out FRESH
# native ASan/UBSan test
proof/frama-c/codebase/bsd-socket-misc/native.sh
```

GUI, one command per function and mode (add `--print` to see the command only):

```sh
O=proof/frama-c/codebase/out-bsd-socket-misc/final/gui
G=/home/moy/framac_by_llm_project/LEANin/scripts/gui.py
```

| Function | Eva+WP | WP only |
| --- | --- | --- |
| `socketCmsgFirstHdr` | `python3 $G $O/eva-wp-socketCmsgFirstHdr.json` | `python3 $G $O/wp-socketCmsgFirstHdr.json` |
| `socketCmsgNextHdr` | `python3 $G $O/eva-wp-socketCmsgNextHdr.json` | `python3 $G $O/wp-socketCmsgNextHdr.json` |
| `socketFdZero` | `python3 $G $O/eva-wp-socketFdZero.json` | `python3 $G $O/wp-socketFdZero.json` |
| `socketFdSet` | `python3 $G $O/eva-wp-socketFdSet.json` | `python3 $G $O/wp-socketFdSet.json` |
| `socketFdClr` | `python3 $G $O/eva-wp-socketFdClr.json` | `python3 $G $O/wp-socketFdClr.json` |
| `socketFdIsSet` | `python3 $G $O/eva-wp-socketFdIsSet.json` | `python3 $G $O/wp-socketFdIsSet.json` |
| `socketSetErrnoCode` | `python3 $G $O/eva-wp-socketSetErrnoCode.json` | `python3 $G $O/wp-socketSetErrnoCode.json` |
| `socketTranslateErrorCode` | `python3 $G $O/eva-wp-socketTranslateErrorCode.json` | `python3 $G $O/wp-socketTranslateErrorCode.json` |

All 16 commands resolve with `--print`. Two were also run in batch (6/6 and 17/17). The
windows themselves were not opened.

## Contracts

- Sidecars changed: `specs/contracts/CycloneTCP/core/bsd_socket_misc.c.acsl.in`, the two `Cmsg`
  declarations in `bsd_socket.h.acsl.in`, and their entries in `catalog.json`.
- All functions: `terminates \true`, `exits \false`, exact `assigns`. Memory is required only
  where the C reads it. A `NextHdr` result lies inside the buffer and is aligned.
- Descriptor sets guarantee initialized entries, so calls can be chained.
- The errno contracts hold for the default empty hook only.
- Gaps: the descriptor-set and errno functions have contracts on their definitions but not
  on their header declarations. No production caller of the `Cmsg`/`Fd` functions was
  found in the repository.

## Code findings

No defect found in this copy and no fix applied. The earlier `socketCmsgNextHdr`
alignment/overflow repair was already present (`fixes/PENDING.md`, P18).

## Other checks

- Catalog: 976 sources, 12,771 contract sites, pass.
- Import: 396 interfaces, 19 global blocks and 13 bodies match exactly after expanding typedefs
  inside ACSL. The stock tool compares spelling only and rejects this file, because Frama-C
  33 prints typedefs expanded; `verify.py` repeats the strict comparison. A tampered bound
  was rejected.
- Importer tests: 57/57.
- Vacuity smoke tests 46/46, on a development view before the final lemma change.
- Three seeded bugs each raised an Eva alarm (same development view).
- Native ASan/UBSan: 5,710,917 checks pass; the alignment mutant fails as intended.

## Frama-C 33 limitations met

| Limitation | Workaround |
| --- | --- |
| WP skips `\aligned` | Eva proves it in the context |
| A second memory model in one process aborts ("Duplicate definition") | one process per model |
| `-wp-fct` leaves lemmas out, also with `-wp-prop @lemma` | separate lemma stage |
| A tactic child that simplifies to `true` is recorded as unproved | slack term `(x % 8) / 8` |
| `-acsl-import` declares lemmas in reverse order | helper placed last |

## Setup changes outside the repository

`claude/Common`, `claude/CycloneCRYPTO` and `claude/CycloneSSL` are symlinks I added to the sibling
directories; the importer needs them and this checkout lacked them.
