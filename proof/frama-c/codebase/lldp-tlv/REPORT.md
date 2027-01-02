# LEANin report: the reserved LLDP files

Runtime safety and termination of the 92 reserved functions in 7 files, run on 2027-01-01.

**Result: Eva and WP together prove every property of all 92 functions, for the contexts and
assumptions below. WP alone proves every property of 22 functions. Two C defects were fixed first;
the results hold for the fixed code.** Nothing here has been independently reviewed.

## Scope

| Item | Value |
| --- | --- |
| Target | `lldp_mgmt.c`, `lldp_tlv.c`, `lldp_ext_dot1.c`, `lldp_ext_dot3.c`, `lldp_ext_med.c`, `lldp_debug.c`, `lldp_procedures.c` |
| Source | private copy `claude/CycloneTCP`, with [two fixes](../../../../fixes/lldp-tlv-and-power-extension/README.md); the other five files are unchanged |
| Profile | `x86_64`, `LLDP_SUPPORT` enabled, `LLDP_MAX_LLDPDU_SIZE` 500, no RTOS |
| Tools | Frama-C 33.0, Alt-Ergo 2.4.3, Z3 4.13.3, CVC5 1.2.1 |
| Properties | RTE checks incl. initialization and invalid pointers, contracts, termination |
| Evidence | `../out-lldp-tlv/final/` (git-ignored): `index.json` names the run behind each result |

## Counts

One property is one line of Frama-C's property report, plus the loop variants, which that report omits.

| File | Functions | Properties | Eva or WP | WP alone | Functions complete with WP alone |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lldp/lldp_mgmt.c` | 49 | 1342 | 1342 | 1140 | 19 |
| `lldp/lldp_tlv.c` | 9 | 676 | 676 | 508 | 1 |
| `lldp/lldp_ext_dot1.c` | 5 | 369 | 369 | 270 | 0 |
| `lldp/lldp_ext_dot3.c` | 6 | 342 | 342 | 221 | 0 |
| `lldp/lldp_ext_med.c` | 12 | 554 | 554 | 444 | 0 |
| `lldp/lldp_debug.c` | 3 | 32 | 31 | 27 | 1 |
| `lldp/lldp_procedures.c` | 8 | 586 | 586 | 516 | 1 |
| **Total** | **92** | **3901** | **3900** | **3126** | **22** |

**The one missing property** is the variant of a loop in `lldpDumpDataUnit` that exists only in the
verbose build (`LLDP_TRACE_LEVEL=6`). It is proved there: `lldpDumpDataUnit` 35/35, `lldpDumpTlv`
136/136 (WP alone 30 and 23).

## How to read the two result sets

- **Eva or WP.** Each property is proved by Eva in a context, or by WP. These are separate runs on the
  same text, merged by `tallyf.py`. An Eva result counts only if every entry of a context group agrees.
- **WP alone.** Proved by WP, for all callers that satisfy the contracts. WP assumes each assertion before
  the goal, and some of those assertions are proved only by Eva. So where a function is not complete with
  WP alone, its WP results partly depend on Eva.
- WP 33 skips `\aligned` and `\valid_function`; those checks rest on Eva.
- WP facts about multi-byte or bit fields reached through a packed header are not counted in `Typed+Cast`,
  which places them on the wrong bytes. They count only from Eva or from the `Bytes` model.

## Assumptions

Contracts and models that are **not proved**:

| Assumption | Where |
| --- | --- |
| `lldpFindNeighborEntry` and `lldpCheckDataUnit` satisfy their contracts (WP only; Eva runs the real code) | `assumptions/lldp_misc.h` |
| `socketSendMsg` returns and changes nothing in LLDP memory | `assumptions/socket.h` |
| A registered send callback may rewrite the frame, leaves it well formed, and returns | `models/lldp/send_callback.h` |
| Copying initialized bytes with `memcpy`/`memmove` gives initialized bytes; the C library calls return | `models/lldp/mem_init.h` |
| Mutex, clock and scheduler calls behave as in the no-RTOS port | `models/lldp/mem_init.h` |
| In the verbose build, `stderr` is separate from LLDP memory | `models/lldp/mem_init.h` |
| `lldpGetParamName` is given a list of at most `UINT_MAX` entries | its contract |

Concurrency is out of scope. Other builds (RTOS ports, other sizes or feature switches) were not run.

**Eva contexts are bounded:** 0 to 3 ports and neighbors for setters and getters, one port and 0 to 2 neighbors
for the procedures, any packet contents and any length up to 500 bytes. Strings go up to 39 characters,
protocol identities and locations up to 300 bytes. Tables are initialized, as `lldpInit` leaves them. A property
proved only by Eva is proved for these contexts, not for every table size.

## Code findings

Both fixes, with patch and regression script, are in
[`fixes/lldp-tlv-and-power-extension`](../../../../fixes/lldp-tlv-and-power-extension/README.md).

1. **`lldpSetTlv`, `lldpSetOrgDefTlv`: length not checked.** A length close to `SIZE_MAX` wraps and reaches
   `memcpy`. With larger frames than the default, a 600-byte string is stored but reads back as 88 bytes.
2. **`lldpDot3SetLocalPowerViaMdi`: two fields never written.** The caller's `pd4pid` is ignored and bits left in
   the shared buffer are sent in place of `pd4pid` and `reserved`.

Not changed, for the maintainers to judge:

- `lldpMgmtGetRemoteUnknownTlv` and `lldpMgmtGetRemoteOrgDefInfo` do not check `entry` for NULL, unlike similar
  getters. The contracts require a valid entry.
- The comments in `lldp_ext_dot1.h` give wrong offsets for the VLAN name field (the real offset is 3).

## Contracts

- Sidecars for the 7 C files and their headers, in `specs/contracts/CycloneTCP/lldp/`, with their `catalog.json` entries.
- Preconditions cover only memory the C reads or writes on that path. NULL and out-of-range arguments that the C
  rejects stay allowed.
- **Address searches** (`lldpMgmtFindLocalMgmtAddr`, `lldpMgmtFindRemoteMgmtAddr`): with length 0 the address must
  still be an object pointer, because `memcmp` requires it. All callers in the library pass a local array.
- `model/tlv_contracts.h` repeats the `lldp_tlv.c` contracts for the other files. It states one postcondition of
  `lldpGetNextTlv` as a single clause where the C file has two; the meaning is the same.

## Contradictions found and removed

WP proves anything from contradictory hypotheses. Contradiction checks (`-wp-smoke-tests`) found three causes in
earlier versions of these proofs. The affected results were discarded and redone.

| Cause | Functions | Remedy |
| --- | --- | --- |
| Bit-field layout in `Typed+Cast` contradicts true facts about the bytes | `lldpGetNextTlv` | Model `Typed`; Eva proves where the value pointer points |
| WP turns `\dangling` in the library contract of `memcmp` into false, in every model | `lldpDot1SetLocalProtocolId`, both address searches, `lldpRxProcessFrame` | `model/no_dangling.h` hides that clause from WP; Eva proves it. Same remedy as `models/string-no-non-escaping` |
| One cell for a `uint16_t` contradicts reading its two bytes | `lldpMibConstrShutdownLldpdu` | Model `Typed` |

Final state: all 92 functions pass in their main WP model, and the six that also use `Bytes` pass there.
These checks do not prove consistency: they miss a contradiction that needs a special case. The three functions
where `memcmp` was such a case were probed directly, and `false` is no longer provable there.

## Eva or WP, by function

**`lldp/lldp_mgmt.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMgmtLock` | 4/4 | complete |
| `lldpMgmtUnlock` | 4/4 | complete |
| `lldpMgmtSetMsgTxInterval` | 24/24 | complete |
| `lldpMgmtSetMsgTxHold` | 24/24 | complete |
| `lldpMgmtSetReinitDelay` | 13/13 | complete |
| `lldpMgmtSetTxDelay` | 13/13 | complete |
| `lldpMgmtSetNotificationInterval` | 13/13 | complete |
| `lldpMgmtSetAdminStatus` | 30/30 | complete |
| `lldpMgmtSetNotificationEnable` | 22/22 | complete |
| `lldpMgmtSetBasicTlvFilter` | 29/29 | complete |
| `lldpMgmtGetMsgTxInterval` | 13/13 | complete |
| `lldpMgmtGetMsgTxHold` | 13/13 | complete |
| `lldpMgmtGetReinitDelay` | 13/13 | complete |
| `lldpMgmtGetTxDelay` | 13/13 | complete |
| `lldpMgmtGetNotificationInterval` | 13/13 | complete |
| `lldpMgmtGetAdminStatus` | 23/23 | complete |
| `lldpMgmtGetNotificationEnable` | 23/23 | complete |
| `lldpMgmtGetMibBasicTlvsTxEnable` | 23/23 | complete |
| `lldpMgmtGetLocalChassisId` | 37/37 | complete |
| `lldpMgmtGetLocalPortId` | 45/45 | complete |
| `lldpMgmtGetLocalPortDesc` | 37/37 | complete |
| `lldpMgmtGetLocalSysName` | 29/29 | complete |
| `lldpMgmtGetLocalSysDesc` | 29/29 | complete |
| `lldpMgmtGetLocalSysCap` | 35/35 | complete |
| `lldpMgmtFindLocalMgmtAddr` | 103/103 | complete |
| `lldpMgmtGetLocalMgmtAddr` | 80/80 | complete |
| `lldpMgmtFindRemoteTableEntry` | 33/33 | complete |
| `lldpMgmtGetRemoteChassisId` | 37/37 | complete |
| `lldpMgmtGetRemotePortId` | 37/37 | complete |
| `lldpMgmtGetRemotePortDesc` | 29/29 | complete |
| `lldpMgmtGetRemoteSysName` | 29/29 | complete |
| `lldpMgmtGetRemoteSysDesc` | 29/29 | complete |
| `lldpMgmtGetRemoteSysCap` | 35/35 | complete |
| `lldpMgmtFindRemoteMgmtAddr` | 88/88 | complete |
| `lldpMgmtGetRemoteMgmtAddr` | 70/70 | complete |
| `lldpMgmtGetRemoteUnknownTlv` | 12/12 | complete |
| `lldpMgmtGetRemoteOrgDefInfo` | 12/12 | complete |
| `lldpMgmtGetStatsFramesOutTotal` | 23/23 | complete |
| `lldpMgmtGetStatsFramesDiscardedTotal` | 23/23 | complete |
| `lldpMgmtGetStatsFramesInErrorsTotal` | 23/23 | complete |
| `lldpMgmtGetStatsFramesInTotal` | 23/23 | complete |
| `lldpMgmtGetStatsTLVsDiscardedTotal` | 23/23 | complete |
| `lldpMgmtGetStatsTLVsUnrecognizedTotal` | 23/23 | complete |
| `lldpMgmtGetStatsAgeoutsTotal` | 23/23 | complete |
| `lldpMgmtGetStatsRemTablesLastChangeTime` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesInserts` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesDeletes` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesDrops` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesAgeouts` | 13/13 | complete |

**`lldp/lldp_tlv.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpSetTlv` | 130/130 | complete |
| `lldpGetTlv` | 40/40 | complete |
| `lldpGetFirstTlv` | 22/22 | complete |
| `lldpGetNextTlv` | 72/72 | complete |
| `lldpDeleteTlv` | 50/50 | complete |
| `lldpDecodeMgmtAddrTlv` | 46/46 | complete |
| `lldpSetOrgDefTlv` | 171/171 | complete |
| `lldpGetOrgDefTlv` | 70/70 | complete |
| `lldpDeleteOrgDefTlv` | 75/75 | complete |

**`lldp/lldp_ext_dot1.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDot1SetLocalPortVlanId` | 41/41 | complete |
| `lldpDot1SetLocalPortProtoVlanId` | 82/82 | complete |
| `lldpDot1SetLocalVlanName` | 106/106 | complete |
| `lldpDot1SetLocalProtocolId` | 93/93 | complete |
| `lldpDot1DeleteLocalTlv` | 47/47 | complete |

**`lldp/lldp_ext_dot3.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDot3SetLocalMacPhyConfigStatus` | 45/45 | complete |
| `lldpDot3SetLocalPowerViaMdi` | 120/120 | complete |
| `lldpDot3SetLocalLinkAggregation` | 43/43 | complete |
| `lldpDot3SetLocalMaxFrameSize` | 41/41 | complete |
| `lldpDot3SetLocalPowerViaMdiMeas` | 46/46 | complete |
| `lldpDot3DeleteLocalTlv` | 47/47 | complete |

**`lldp/lldp_ext_med.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMedSetLocalCap` | 35/35 | complete |
| `lldpMedSetLocalNetworkPolicy` | 110/110 | complete |
| `lldpMedSetLocalLocationId` | 92/92 | complete |
| `lldpMedSetLocalExtPowerViaMdi` | 47/47 | complete |
| `lldpMedSetLocalHardwareRevision` | 30/30 | complete |
| `lldpMedSetLocalFirmwareRevision` | 30/30 | complete |
| `lldpMedSetLocalSoftwareRevision` | 30/30 | complete |
| `lldpMedSetLocalSerialNumber` | 30/30 | complete |
| `lldpMedSetLocalManufacturerName` | 30/30 | complete |
| `lldpMedSetLocalModelName` | 30/30 | complete |
| `lldpMedSetLocalAssetId` | 30/30 | complete |
| `lldpMedDeleteLocalTlv` | 60/60 | complete |

**`lldp/lldp_debug.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDumpDataUnit` | 4/5 | verbose-only loop, see note |
| `lldpDumpTlv` | 3/3 | complete |
| `lldpGetParamName` | 24/24 | complete |

**`lldp/lldp_procedures.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMibConstrInfoLldpdu` | 158/158 | complete |
| `lldpMibConstrShutdownLldpdu` | 76/76 | complete |
| `lldpTxFrame` | 39/39 | complete |
| `lldpTxInitializeLLDP` | 5/5 | complete |
| `lldpMibDeleteObjects` | 58/58 | complete |
| `lldpMibUpdateObjects` | 91/91 | complete |
| `lldpRxInitializeLLDP` | 48/48 | complete |
| `lldpRxProcessFrame` | 111/111 | complete |

## WP alone, by function

**`lldp/lldp_mgmt.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMgmtLock` | 4/4 | complete |
| `lldpMgmtUnlock` | 4/4 | complete |
| `lldpMgmtSetMsgTxInterval` | 24/24 | complete |
| `lldpMgmtSetMsgTxHold` | 24/24 | complete |
| `lldpMgmtSetReinitDelay` | 13/13 | complete |
| `lldpMgmtSetTxDelay` | 13/13 | complete |
| `lldpMgmtSetNotificationInterval` | 13/13 | complete |
| `lldpMgmtSetAdminStatus` | 29/30 | 1 left to Eva |
| `lldpMgmtSetNotificationEnable` | 21/22 | 1 left to Eva |
| `lldpMgmtSetBasicTlvFilter` | 28/29 | 1 left to Eva |
| `lldpMgmtGetMsgTxInterval` | 13/13 | complete |
| `lldpMgmtGetMsgTxHold` | 13/13 | complete |
| `lldpMgmtGetReinitDelay` | 13/13 | complete |
| `lldpMgmtGetTxDelay` | 13/13 | complete |
| `lldpMgmtGetNotificationInterval` | 13/13 | complete |
| `lldpMgmtGetAdminStatus` | 22/23 | 1 left to Eva |
| `lldpMgmtGetNotificationEnable` | 22/23 | 1 left to Eva |
| `lldpMgmtGetMibBasicTlvsTxEnable` | 22/23 | 1 left to Eva |
| `lldpMgmtGetLocalChassisId` | 27/37 | 10 left to Eva |
| `lldpMgmtGetLocalPortId` | 34/45 | 11 left to Eva |
| `lldpMgmtGetLocalPortDesc` | 33/37 | 4 left to Eva |
| `lldpMgmtGetLocalSysName` | 26/29 | 3 left to Eva |
| `lldpMgmtGetLocalSysDesc` | 26/29 | 3 left to Eva |
| `lldpMgmtGetLocalSysCap` | 23/35 | 12 left to Eva |
| `lldpMgmtFindLocalMgmtAddr` | 84/103 | 19 left to Eva |
| `lldpMgmtGetLocalMgmtAddr` | 46/80 | 34 left to Eva |
| `lldpMgmtFindRemoteTableEntry` | 32/33 | 1 left to Eva |
| `lldpMgmtGetRemoteChassisId` | 27/37 | 10 left to Eva |
| `lldpMgmtGetRemotePortId` | 27/37 | 10 left to Eva |
| `lldpMgmtGetRemotePortDesc` | 26/29 | 3 left to Eva |
| `lldpMgmtGetRemoteSysName` | 26/29 | 3 left to Eva |
| `lldpMgmtGetRemoteSysDesc` | 26/29 | 3 left to Eva |
| `lldpMgmtGetRemoteSysCap` | 23/35 | 12 left to Eva |
| `lldpMgmtFindRemoteMgmtAddr` | 71/88 | 17 left to Eva |
| `lldpMgmtGetRemoteMgmtAddr` | 36/70 | 34 left to Eva |
| `lldpMgmtGetRemoteUnknownTlv` | 12/12 | complete |
| `lldpMgmtGetRemoteOrgDefInfo` | 12/12 | complete |
| `lldpMgmtGetStatsFramesOutTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsFramesDiscardedTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsFramesInErrorsTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsFramesInTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsTLVsDiscardedTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsTLVsUnrecognizedTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsAgeoutsTotal` | 22/23 | 1 left to Eva |
| `lldpMgmtGetStatsRemTablesLastChangeTime` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesInserts` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesDeletes` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesDrops` | 13/13 | complete |
| `lldpMgmtGetStatsRemTablesAgeouts` | 13/13 | complete |

**`lldp/lldp_tlv.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpSetTlv` | 111/130 | 19 left to Eva |
| `lldpGetTlv` | 37/40 | 3 left to Eva |
| `lldpGetFirstTlv` | 22/22 | complete |
| `lldpGetNextTlv` | 45/72 | 27 left to Eva |
| `lldpDeleteTlv` | 49/50 | 1 left to Eva |
| `lldpDecodeMgmtAddrTlv` | 33/46 | 13 left to Eva |
| `lldpSetOrgDefTlv` | 113/171 | 58 left to Eva |
| `lldpGetOrgDefTlv` | 46/70 | 24 left to Eva |
| `lldpDeleteOrgDefTlv` | 52/75 | 23 left to Eva |

**`lldp/lldp_ext_dot1.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDot1SetLocalPortVlanId` | 35/41 | 6 left to Eva |
| `lldpDot1SetLocalPortProtoVlanId` | 63/82 | 19 left to Eva |
| `lldpDot1SetLocalVlanName` | 65/106 | 41 left to Eva |
| `lldpDot1SetLocalProtocolId` | 63/93 | 30 left to Eva |
| `lldpDot1DeleteLocalTlv` | 44/47 | 3 left to Eva |

**`lldp/lldp_ext_dot3.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDot3SetLocalMacPhyConfigStatus` | 35/45 | 10 left to Eva |
| `lldpDot3SetLocalPowerViaMdi` | 37/120 | 83 left to Eva |
| `lldpDot3SetLocalLinkAggregation` | 35/43 | 8 left to Eva |
| `lldpDot3SetLocalMaxFrameSize` | 35/41 | 6 left to Eva |
| `lldpDot3SetLocalPowerViaMdiMeas` | 35/46 | 11 left to Eva |
| `lldpDot3DeleteLocalTlv` | 44/47 | 3 left to Eva |

**`lldp/lldp_ext_med.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMedSetLocalCap` | 28/35 | 7 left to Eva |
| `lldpMedSetLocalNetworkPolicy` | 71/110 | 39 left to Eva |
| `lldpMedSetLocalLocationId` | 63/92 | 29 left to Eva |
| `lldpMedSetLocalExtPowerViaMdi` | 36/47 | 11 left to Eva |
| `lldpMedSetLocalHardwareRevision` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalFirmwareRevision` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalSoftwareRevision` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalSerialNumber` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalManufacturerName` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalModelName` | 27/30 | 3 left to Eva |
| `lldpMedSetLocalAssetId` | 27/30 | 3 left to Eva |
| `lldpMedDeleteLocalTlv` | 57/60 | 3 left to Eva |

**`lldp/lldp_debug.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpDumpDataUnit` | 4/5 | 1 left to Eva (1 verbose-only) |
| `lldpDumpTlv` | 3/3 | complete |
| `lldpGetParamName` | 20/24 | 4 left to Eva |

**`lldp/lldp_procedures.c`**

| Function | Proved | Status |
| --- | ---: | --- |
| `lldpMibConstrInfoLldpdu` | 143/158 | 15 left to Eva |
| `lldpMibConstrShutdownLldpdu` | 69/76 | 7 left to Eva |
| `lldpTxFrame` | 33/39 | 6 left to Eva |
| `lldpTxInitializeLLDP` | 5/5 | complete |
| `lldpMibDeleteObjects` | 54/58 | 4 left to Eva |
| `lldpMibUpdateObjects` | 75/91 | 16 left to Eva |
| `lldpRxInitializeLLDP` | 45/48 | 3 left to Eva |
| `lldpRxProcessFrame` | 92/111 | 19 left to Eva |

## Replay

From the `CycloneTCP` root, with the solvers on `PATH`:

```sh
export PATH=/home/moy/framac_by_llm_project/.proof-tools/bin:$PATH
K=proof/frama-c/codebase/lldp-tlv/replay.py
W=proof/frama-c/codebase/out-lldp-tlv/work      # already prepared; for a new one: python3 -B $K prepare FRESH
python3 -B $K function $W lldpTxFrame           # one function
python3 -B $K all $W                            # all proofs, several hours on 8 cores; resumable
python3 -B $K smoke $W                          # contradiction checks; resumable
python3 -B $K tally $W                          # recount
```

Solver time limits are short, so a busy machine can leave goals open; run those functions again. The `smoke` command
covers each function's main model; the six `Bytes` checks are in the evidence only.

GUI commands, with `K` and `W` as above. Add `--print` to see the Frama-C command only. Each opens **one** run, so it
can show open goals that the full plan closes with other contexts, models or time limits.

| Function | Eva, then WP | WP only |
| --- | --- | --- |
| `lldpMgmtLock` | `python3 -B $K gui-eva $W lldpMgmtLock` | `python3 -B $K gui-wp $W lldpMgmtLock` |
| `lldpMgmtUnlock` | `python3 -B $K gui-eva $W lldpMgmtUnlock` | `python3 -B $K gui-wp $W lldpMgmtUnlock` |
| `lldpMgmtSetMsgTxInterval` | `python3 -B $K gui-eva $W lldpMgmtSetMsgTxInterval` | `python3 -B $K gui-wp $W lldpMgmtSetMsgTxInterval` |
| `lldpMgmtSetMsgTxHold` | `python3 -B $K gui-eva $W lldpMgmtSetMsgTxHold` | `python3 -B $K gui-wp $W lldpMgmtSetMsgTxHold` |
| `lldpMgmtSetReinitDelay` | `python3 -B $K gui-eva $W lldpMgmtSetReinitDelay` | `python3 -B $K gui-wp $W lldpMgmtSetReinitDelay` |
| `lldpMgmtSetTxDelay` | `python3 -B $K gui-eva $W lldpMgmtSetTxDelay` | `python3 -B $K gui-wp $W lldpMgmtSetTxDelay` |
| `lldpMgmtSetNotificationInterval` | `python3 -B $K gui-eva $W lldpMgmtSetNotificationInterval` | `python3 -B $K gui-wp $W lldpMgmtSetNotificationInterval` |
| `lldpMgmtSetAdminStatus` | `python3 -B $K gui-eva $W lldpMgmtSetAdminStatus` | `python3 -B $K gui-wp $W lldpMgmtSetAdminStatus` |
| `lldpMgmtSetNotificationEnable` | `python3 -B $K gui-eva $W lldpMgmtSetNotificationEnable` | `python3 -B $K gui-wp $W lldpMgmtSetNotificationEnable` |
| `lldpMgmtSetBasicTlvFilter` | `python3 -B $K gui-eva $W lldpMgmtSetBasicTlvFilter` | `python3 -B $K gui-wp $W lldpMgmtSetBasicTlvFilter` |
| `lldpMgmtGetMsgTxInterval` | `python3 -B $K gui-eva $W lldpMgmtGetMsgTxInterval` | `python3 -B $K gui-wp $W lldpMgmtGetMsgTxInterval` |
| `lldpMgmtGetMsgTxHold` | `python3 -B $K gui-eva $W lldpMgmtGetMsgTxHold` | `python3 -B $K gui-wp $W lldpMgmtGetMsgTxHold` |
| `lldpMgmtGetReinitDelay` | `python3 -B $K gui-eva $W lldpMgmtGetReinitDelay` | `python3 -B $K gui-wp $W lldpMgmtGetReinitDelay` |
| `lldpMgmtGetTxDelay` | `python3 -B $K gui-eva $W lldpMgmtGetTxDelay` | `python3 -B $K gui-wp $W lldpMgmtGetTxDelay` |
| `lldpMgmtGetNotificationInterval` | `python3 -B $K gui-eva $W lldpMgmtGetNotificationInterval` | `python3 -B $K gui-wp $W lldpMgmtGetNotificationInterval` |
| `lldpMgmtGetAdminStatus` | `python3 -B $K gui-eva $W lldpMgmtGetAdminStatus` | `python3 -B $K gui-wp $W lldpMgmtGetAdminStatus` |
| `lldpMgmtGetNotificationEnable` | `python3 -B $K gui-eva $W lldpMgmtGetNotificationEnable` | `python3 -B $K gui-wp $W lldpMgmtGetNotificationEnable` |
| `lldpMgmtGetMibBasicTlvsTxEnable` | `python3 -B $K gui-eva $W lldpMgmtGetMibBasicTlvsTxEnable` | `python3 -B $K gui-wp $W lldpMgmtGetMibBasicTlvsTxEnable` |
| `lldpMgmtGetLocalChassisId` | `python3 -B $K gui-eva $W lldpMgmtGetLocalChassisId` | `python3 -B $K gui-wp $W lldpMgmtGetLocalChassisId` |
| `lldpMgmtGetLocalPortId` | `python3 -B $K gui-eva $W lldpMgmtGetLocalPortId` | `python3 -B $K gui-wp $W lldpMgmtGetLocalPortId` |
| `lldpMgmtGetLocalPortDesc` | `python3 -B $K gui-eva $W lldpMgmtGetLocalPortDesc` | `python3 -B $K gui-wp $W lldpMgmtGetLocalPortDesc` |
| `lldpMgmtGetLocalSysName` | `python3 -B $K gui-eva $W lldpMgmtGetLocalSysName` | `python3 -B $K gui-wp $W lldpMgmtGetLocalSysName` |
| `lldpMgmtGetLocalSysDesc` | `python3 -B $K gui-eva $W lldpMgmtGetLocalSysDesc` | `python3 -B $K gui-wp $W lldpMgmtGetLocalSysDesc` |
| `lldpMgmtGetLocalSysCap` | `python3 -B $K gui-eva $W lldpMgmtGetLocalSysCap` | `python3 -B $K gui-wp $W lldpMgmtGetLocalSysCap` |
| `lldpMgmtFindLocalMgmtAddr` | `python3 -B $K gui-eva $W lldpMgmtFindLocalMgmtAddr` | `python3 -B $K gui-wp $W lldpMgmtFindLocalMgmtAddr` |
| `lldpMgmtGetLocalMgmtAddr` | `python3 -B $K gui-eva $W lldpMgmtGetLocalMgmtAddr` | `python3 -B $K gui-wp $W lldpMgmtGetLocalMgmtAddr` |
| `lldpMgmtFindRemoteTableEntry` | `python3 -B $K gui-eva $W lldpMgmtFindRemoteTableEntry` | `python3 -B $K gui-wp $W lldpMgmtFindRemoteTableEntry` |
| `lldpMgmtGetRemoteChassisId` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteChassisId` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteChassisId` |
| `lldpMgmtGetRemotePortId` | `python3 -B $K gui-eva $W lldpMgmtGetRemotePortId` | `python3 -B $K gui-wp $W lldpMgmtGetRemotePortId` |
| `lldpMgmtGetRemotePortDesc` | `python3 -B $K gui-eva $W lldpMgmtGetRemotePortDesc` | `python3 -B $K gui-wp $W lldpMgmtGetRemotePortDesc` |
| `lldpMgmtGetRemoteSysName` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteSysName` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteSysName` |
| `lldpMgmtGetRemoteSysDesc` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteSysDesc` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteSysDesc` |
| `lldpMgmtGetRemoteSysCap` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteSysCap` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteSysCap` |
| `lldpMgmtFindRemoteMgmtAddr` | `python3 -B $K gui-eva $W lldpMgmtFindRemoteMgmtAddr` | `python3 -B $K gui-wp $W lldpMgmtFindRemoteMgmtAddr` |
| `lldpMgmtGetRemoteMgmtAddr` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteMgmtAddr` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteMgmtAddr` |
| `lldpMgmtGetRemoteUnknownTlv` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteUnknownTlv` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteUnknownTlv` |
| `lldpMgmtGetRemoteOrgDefInfo` | `python3 -B $K gui-eva $W lldpMgmtGetRemoteOrgDefInfo` | `python3 -B $K gui-wp $W lldpMgmtGetRemoteOrgDefInfo` |
| `lldpMgmtGetStatsFramesOutTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsFramesOutTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsFramesOutTotal` |
| `lldpMgmtGetStatsFramesDiscardedTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsFramesDiscardedTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsFramesDiscardedTotal` |
| `lldpMgmtGetStatsFramesInErrorsTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsFramesInErrorsTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsFramesInErrorsTotal` |
| `lldpMgmtGetStatsFramesInTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsFramesInTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsFramesInTotal` |
| `lldpMgmtGetStatsTLVsDiscardedTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsTLVsDiscardedTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsTLVsDiscardedTotal` |
| `lldpMgmtGetStatsTLVsUnrecognizedTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsTLVsUnrecognizedTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsTLVsUnrecognizedTotal` |
| `lldpMgmtGetStatsAgeoutsTotal` | `python3 -B $K gui-eva $W lldpMgmtGetStatsAgeoutsTotal` | `python3 -B $K gui-wp $W lldpMgmtGetStatsAgeoutsTotal` |
| `lldpMgmtGetStatsRemTablesLastChangeTime` | `python3 -B $K gui-eva $W lldpMgmtGetStatsRemTablesLastChangeTime` | `python3 -B $K gui-wp $W lldpMgmtGetStatsRemTablesLastChangeTime` |
| `lldpMgmtGetStatsRemTablesInserts` | `python3 -B $K gui-eva $W lldpMgmtGetStatsRemTablesInserts` | `python3 -B $K gui-wp $W lldpMgmtGetStatsRemTablesInserts` |
| `lldpMgmtGetStatsRemTablesDeletes` | `python3 -B $K gui-eva $W lldpMgmtGetStatsRemTablesDeletes` | `python3 -B $K gui-wp $W lldpMgmtGetStatsRemTablesDeletes` |
| `lldpMgmtGetStatsRemTablesDrops` | `python3 -B $K gui-eva $W lldpMgmtGetStatsRemTablesDrops` | `python3 -B $K gui-wp $W lldpMgmtGetStatsRemTablesDrops` |
| `lldpMgmtGetStatsRemTablesAgeouts` | `python3 -B $K gui-eva $W lldpMgmtGetStatsRemTablesAgeouts` | `python3 -B $K gui-wp $W lldpMgmtGetStatsRemTablesAgeouts` |
| `lldpSetTlv` | `python3 -B $K gui-eva $W lldpSetTlv` | `python3 -B $K gui-wp $W lldpSetTlv` |
| `lldpGetTlv` | `python3 -B $K gui-eva $W lldpGetTlv` | `python3 -B $K gui-wp $W lldpGetTlv` |
| `lldpGetFirstTlv` | `python3 -B $K gui-eva $W lldpGetFirstTlv` | `python3 -B $K gui-wp $W lldpGetFirstTlv` |
| `lldpGetNextTlv` | `python3 -B $K gui-eva $W lldpGetNextTlv` | `python3 -B $K gui-wp $W lldpGetNextTlv` |
| `lldpDeleteTlv` | `python3 -B $K gui-eva $W lldpDeleteTlv` | `python3 -B $K gui-wp $W lldpDeleteTlv` |
| `lldpDecodeMgmtAddrTlv` | `python3 -B $K gui-eva $W lldpDecodeMgmtAddrTlv` | `python3 -B $K gui-wp $W lldpDecodeMgmtAddrTlv` |
| `lldpSetOrgDefTlv` | `python3 -B $K gui-eva $W lldpSetOrgDefTlv` | `python3 -B $K gui-wp $W lldpSetOrgDefTlv` |
| `lldpGetOrgDefTlv` | `python3 -B $K gui-eva $W lldpGetOrgDefTlv` | `python3 -B $K gui-wp $W lldpGetOrgDefTlv` |
| `lldpDeleteOrgDefTlv` | `python3 -B $K gui-eva $W lldpDeleteOrgDefTlv` | `python3 -B $K gui-wp $W lldpDeleteOrgDefTlv` |
| `lldpDot1SetLocalPortVlanId` | `python3 -B $K gui-eva $W lldpDot1SetLocalPortVlanId` | `python3 -B $K gui-wp $W lldpDot1SetLocalPortVlanId` |
| `lldpDot1SetLocalPortProtoVlanId` | `python3 -B $K gui-eva $W lldpDot1SetLocalPortProtoVlanId` | `python3 -B $K gui-wp $W lldpDot1SetLocalPortProtoVlanId` |
| `lldpDot1SetLocalVlanName` | `python3 -B $K gui-eva $W lldpDot1SetLocalVlanName` | `python3 -B $K gui-wp $W lldpDot1SetLocalVlanName` |
| `lldpDot1SetLocalProtocolId` | `python3 -B $K gui-eva $W lldpDot1SetLocalProtocolId` | `python3 -B $K gui-wp $W lldpDot1SetLocalProtocolId` |
| `lldpDot1DeleteLocalTlv` | `python3 -B $K gui-eva $W lldpDot1DeleteLocalTlv` | `python3 -B $K gui-wp $W lldpDot1DeleteLocalTlv` |
| `lldpDot3SetLocalMacPhyConfigStatus` | `python3 -B $K gui-eva $W lldpDot3SetLocalMacPhyConfigStatus` | `python3 -B $K gui-wp $W lldpDot3SetLocalMacPhyConfigStatus` |
| `lldpDot3SetLocalPowerViaMdi` | `python3 -B $K gui-eva $W lldpDot3SetLocalPowerViaMdi` | `python3 -B $K gui-wp $W lldpDot3SetLocalPowerViaMdi` |
| `lldpDot3SetLocalLinkAggregation` | `python3 -B $K gui-eva $W lldpDot3SetLocalLinkAggregation` | `python3 -B $K gui-wp $W lldpDot3SetLocalLinkAggregation` |
| `lldpDot3SetLocalMaxFrameSize` | `python3 -B $K gui-eva $W lldpDot3SetLocalMaxFrameSize` | `python3 -B $K gui-wp $W lldpDot3SetLocalMaxFrameSize` |
| `lldpDot3SetLocalPowerViaMdiMeas` | `python3 -B $K gui-eva $W lldpDot3SetLocalPowerViaMdiMeas` | `python3 -B $K gui-wp $W lldpDot3SetLocalPowerViaMdiMeas` |
| `lldpDot3DeleteLocalTlv` | `python3 -B $K gui-eva $W lldpDot3DeleteLocalTlv` | `python3 -B $K gui-wp $W lldpDot3DeleteLocalTlv` |
| `lldpMedSetLocalCap` | `python3 -B $K gui-eva $W lldpMedSetLocalCap` | `python3 -B $K gui-wp $W lldpMedSetLocalCap` |
| `lldpMedSetLocalNetworkPolicy` | `python3 -B $K gui-eva $W lldpMedSetLocalNetworkPolicy` | `python3 -B $K gui-wp $W lldpMedSetLocalNetworkPolicy` |
| `lldpMedSetLocalLocationId` | `python3 -B $K gui-eva $W lldpMedSetLocalLocationId` | `python3 -B $K gui-wp $W lldpMedSetLocalLocationId` |
| `lldpMedSetLocalExtPowerViaMdi` | `python3 -B $K gui-eva $W lldpMedSetLocalExtPowerViaMdi` | `python3 -B $K gui-wp $W lldpMedSetLocalExtPowerViaMdi` |
| `lldpMedSetLocalHardwareRevision` | `python3 -B $K gui-eva $W lldpMedSetLocalHardwareRevision` | `python3 -B $K gui-wp $W lldpMedSetLocalHardwareRevision` |
| `lldpMedSetLocalFirmwareRevision` | `python3 -B $K gui-eva $W lldpMedSetLocalFirmwareRevision` | `python3 -B $K gui-wp $W lldpMedSetLocalFirmwareRevision` |
| `lldpMedSetLocalSoftwareRevision` | `python3 -B $K gui-eva $W lldpMedSetLocalSoftwareRevision` | `python3 -B $K gui-wp $W lldpMedSetLocalSoftwareRevision` |
| `lldpMedSetLocalSerialNumber` | `python3 -B $K gui-eva $W lldpMedSetLocalSerialNumber` | `python3 -B $K gui-wp $W lldpMedSetLocalSerialNumber` |
| `lldpMedSetLocalManufacturerName` | `python3 -B $K gui-eva $W lldpMedSetLocalManufacturerName` | `python3 -B $K gui-wp $W lldpMedSetLocalManufacturerName` |
| `lldpMedSetLocalModelName` | `python3 -B $K gui-eva $W lldpMedSetLocalModelName` | `python3 -B $K gui-wp $W lldpMedSetLocalModelName` |
| `lldpMedSetLocalAssetId` | `python3 -B $K gui-eva $W lldpMedSetLocalAssetId` | `python3 -B $K gui-wp $W lldpMedSetLocalAssetId` |
| `lldpMedDeleteLocalTlv` | `python3 -B $K gui-eva $W lldpMedDeleteLocalTlv` | `python3 -B $K gui-wp $W lldpMedDeleteLocalTlv` |
| `lldpDumpDataUnit` | `python3 -B $K gui-eva $W lldpDumpDataUnit` | `python3 -B $K gui-wp $W lldpDumpDataUnit` |
| `lldpDumpTlv` | `python3 -B $K gui-eva $W lldpDumpTlv` | `python3 -B $K gui-wp $W lldpDumpTlv` |
| `lldpGetParamName` | `python3 -B $K gui-eva $W lldpGetParamName` | `python3 -B $K gui-wp $W lldpGetParamName` |
| `lldpMibConstrInfoLldpdu` | `python3 -B $K gui-eva $W lldpMibConstrInfoLldpdu` | `python3 -B $K gui-wp $W lldpMibConstrInfoLldpdu` |
| `lldpMibConstrShutdownLldpdu` | `python3 -B $K gui-eva $W lldpMibConstrShutdownLldpdu` | `python3 -B $K gui-wp $W lldpMibConstrShutdownLldpdu` |
| `lldpTxFrame` | `python3 -B $K gui-eva $W lldpTxFrame` | `python3 -B $K gui-wp $W lldpTxFrame` |
| `lldpTxInitializeLLDP` | `python3 -B $K gui-eva $W lldpTxInitializeLLDP` | `python3 -B $K gui-wp $W lldpTxInitializeLLDP` |
| `lldpMibDeleteObjects` | `python3 -B $K gui-eva $W lldpMibDeleteObjects` | `python3 -B $K gui-wp $W lldpMibDeleteObjects` |
| `lldpMibUpdateObjects` | `python3 -B $K gui-eva $W lldpMibUpdateObjects` | `python3 -B $K gui-wp $W lldpMibUpdateObjects` |
| `lldpRxInitializeLLDP` | `python3 -B $K gui-eva $W lldpRxInitializeLLDP` | `python3 -B $K gui-wp $W lldpRxInitializeLLDP` |
| `lldpRxProcessFrame` | `python3 -B $K gui-eva $W lldpRxProcessFrame` | `python3 -B $K gui-wp $W lldpRxProcessFrame` |

All 184 commands were built with `--print`. The windows themselves were not opened.

## Other checks

- Catalog: 979 sources, 12,784 contract sites, pass.
- Annotated files rebuilt from the published sidecars equal the verified text, except for 11 assertions used only
  with `Bytes`, which appear as `\true` in the other builds.
- Attachment to the original C: bodies, contracts and logic match for all 7 files, after three spelling
  normalizations listed in `attach.py`. Without them the stock importer stops on these files.
- Importer tests: 134/134. Regression script of the fixes: pass.
