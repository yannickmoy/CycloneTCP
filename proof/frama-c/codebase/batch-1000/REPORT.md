# LEANin report: the 1,000-function batch

Runtime safety and termination of the files in `RESERVED_PROOF_FILES_1000.txt`, run on 2027-01-01.

**This is a checkpoint, not a finished proof.**

- **Runtime safety:** 656 of 1,000 functions have every check proved, within the contexts and assumptions below.
- **Termination:** proved for 390 functions. 365 functions have both.
- **Not analysed:** 289 functions in 18 drivers, because the vendor's device headers are missing.
- **C defects:** fixes in 20 files, applied to the private copy. Results hold for the fixed code.

Nothing here has been independently reviewed.

## Scope

| Item | Value |
| --- | --- |
| Target | 81 files, 1,000 functions; 63 files with 711 functions analysed |
| Source | private copy `claude/CycloneTCP` with [the fixes](../../../../fixes/batch-1000-boundaries/README.md) |
| Profile | `x86_64`; drivers as 32-bit with the vendor headers in `sdk-sources.json`; no RTOS |
| Tools | Frama-C 33.0, Alt-Ergo 2.4.3, Z3 4.13.3, CVC5 1.2.1 |
| Checks | RTE checks with initialization and invalid pointers, and contracts. Termination is counted separately |
| Evidence | `../out-batch1000/runs/` (git-ignored); per-function results in `results.json` |

## Results

One property is one line of Frama-C's report. A repeated line counts only if every occurrence is proved.

| | Functions | All checks proved | Properties | Proved by Eva or WP | Proved by WP |
| --- | ---: | ---: | ---: | ---: | ---: |
| Drivers | 488 | 486 | 10854 | 10854 | 0 |
| Other files | 223 | 170 | 11013 | 10603 | 1035 |
| **Total** | **711** | **656** | **21867** | **21457** | **1035** |

**WP alone is not a full second result.** WP was run for runtime checks only on functions Eva left open, so its
column is low because most functions were never tried. It is complete for 3 functions.

**Eva results are bounded by the contexts** in `work/ctx/`: real calling sequences with arbitrary register values,
packet contents and lengths up to the sizes stated there. They do not cover every table or queue size.

Two interrupt handlers, `msp432e4EthIrqHandler` and `GMAC_Handler` (`pic32cz`), are missing from the tally and are not
counted as proved.

### Files outside the drivers

"Reached" is the number of statements Eva executed in the file's functions.

| File | Functions | All checks proved | Properties | Proved | Reached | Termination proved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `core/bsd_socket.c` | 38 | 33 | 1667 | 1646 | 3376/3514 | 26 |
| `core/tcp_fsm.c` | 12 | 11 | 630 | 629 | 894/907 | 10 |
| `core/tcp_timer.c` | 7 | 7 | 190 | 190 | 256/257 | 5 |
| `http/http_client_auth.c` | 6 | 3 | 505 | 483 | 799/841 | 3 |
| `http/http_client_transport.c` | 7 | 7 | 207 | 207 | 154/154 | 6 |
| `http/http_server.c` | 14 | 14 | 562 | 562 | 957/961 | 6 |
| `http/http_server_auth.c` | 5 | 3 | 334 | 324 | 602/683 | 0 |
| `http/mime.c` | 1 | 1 | 27 | 27 | 47/47 | 0 |
| `http/ssi.c` | 6 | 1 | 382 | 346 | 643/702 | 1 |
| `mibs/lldp_mib_impl_config.c` | 16 | 14 | 490 | 476 | 887/914 | 12 |
| `mibs/lldp_mib_impl_local.c` | 10 | 3 | 371 | 351 | 747/787 | 8 |
| `mibs/lldp_mib_impl_remote.c` | 8 | 0 | 1014 | 950 | 1117/1273 | 4 |
| `mibs/lldp_mib_impl_stats.c` | 9 | 7 | 199 | 195 | 508/527 | 7 |
| `mibs/mib2_impl_udp.c` | 2 | 2 | 170 | 170 | 385/388 | 0 |
| `mibs/snmp_mpd_mib_impl.c` | 5 | 5 | 1 | 1 | 14/14 | 5 |
| `mibs/udp_mib_impl.c` | 3 | 3 | 232 | 232 | 562/580 | 1 |
| `netbios/nbns_client.c` | 3 | 0 | 220 | 204 | 653/677 | 3 |
| `netbios/nbns_responder.c` | 2 | 2 | 194 | 194 | 653/677 | 1 |
| `ppp/ppp_debug.c` | 8 | 3 | 582 | 519 | 485/506 | 8 |
| `ppp/ppp_hdlc.c` | 16 | 15 | 536 | 511 | 303/304 | 15 |
| `ppp/ppp_misc.c` | 7 | 5 | 293 | 280 | 498/546 | 7 |
| `smtp/smtp_client_auth.c` | 3 | 3 | 73 | 73 | 303/359 | 1 |
| `smtp/smtp_client_transport.c` | 9 | 9 | 196 | 196 | 151/151 | 8 |
| `snmp/snmp_agent_dispatch.c` | 4 | 4 | 141 | 141 | 411/411 | 3 |
| `snmp/snmp_agent_inform.c` | 6 | 4 | 282 | 280 | 736/889 | 6 |
| `snmp/snmp_agent_object.c` | 4 | 0 | 778 | 680 | 645/675 | 1 |
| `snmp/snmp_agent_trap.c` | 2 | 1 | 182 | 181 | 716/832 | 2 |
| `syslog/syslog_client_misc.c` | 1 | 1 | 11 | 11 | 8/8 | 0 |
| `web_socket/web_socket_frame.c` | 3 | 3 | 343 | 343 | 266/266 | 1 |
| `web_socket/web_socket_transport.c` | 6 | 6 | 201 | 201 | 151/151 | 4 |

### Drivers

| File | Functions | All checks proved | Properties | Proved | Reached | Termination proved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `apm32f4xx_eth_driver.c` | 15 | 15 | 346 | 346 | 462/465 | 7 |
| `efm32gg11_eth_driver.c` | 14 | 14 | 366 | 366 | 422/426 | 7 |
| `esp32_eth_driver.c` | 14 | 14 | 313 | 313 | 406/406 | 7 |
| `f2838x_eth_driver.c` | 15 | 15 | 282 | 282 | 404/404 | 7 |
| `gd32h7xx_eth1_driver.c` | 15 | 15 | 327 | 327 | 465/468 | 7 |
| `gd32h7xx_eth2_driver.c` | 15 | 15 | 327 | 327 | 465/468 | 7 |
| `lpc175x_eth_driver.c` | 17 | 17 | 277 | 277 | 448/451 | 9 |
| `lpc176x_eth_driver.c` | 15 | 15 | 277 | 277 | 394/397 | 7 |
| `lpc178x_eth_driver.c` | 15 | 15 | 277 | 277 | 394/397 | 7 |
| `lpc18xx_eth_driver.c` | 15 | 15 | 335 | 335 | 431/434 | 6 |
| `lpc23xx_eth_driver.c` | 15 | 15 | 418 | 418 | 360/360 | 7 |
| `lpc43xx_eth_driver.c` | 15 | 15 | 335 | 335 | 441/444 | 6 |
| `lpc54xxx_eth_driver.c` | 14 | 14 | 246 | 246 | 380/385 | 7 |
| `m2sxxx_eth_driver.c` | 14 | 14 | 267 | 267 | 318/321 | 7 |
| `m487_eth_driver.c` | 15 | 15 | 262 | 262 | 347/350 | 8 |
| `m5531_eth_driver.c` | 14 | 14 | 464 | 464 | 429/432 | 7 |
| `mcf5225x_eth_driver.c` | 14 | 14 | 288 | 288 | 380/380 | 6 |
| `mcxe24_eth_driver.c` | 17 | 17 | 331 | 331 | 413/417 | 9 |
| `mcxe31_eth_driver.c` | 15 | 15 | 285 | 285 | 447/465 | 7 |
| `mcxn54_eth_driver.c` | 14 | 14 | 247 | 247 | 385/392 | 7 |
| `mcxn94_eth_driver.c` | 14 | 14 | 247 | 247 | 385/392 | 7 |
| `mimxrt1170_eth3_driver.c` | 14 | 14 | 265 | 265 | 402/406 | 7 |
| `mpfsxxx_eth1_driver.c` | 14 | 14 | 490 | 490 | 597/599 | 7 |
| `mpfsxxx_eth2_driver.c` | 14 | 14 | 490 | 490 | 597/599 | 7 |
| `msp432e4_eth_driver.c` | 16 | 15 | 351 | 351 | 463/463 | 7 |
| `pic32ck_eth_driver.c` | 14 | 14 | 359 | 359 | 431/435 | 7 |
| `pic32cx_eth_driver.c` | 14 | 14 | 356 | 356 | 419/423 | 7 |
| `pic32cz_eth_driver.c` | 14 | 13 | 422 | 422 | 497/501 | 5 |
| `pic32mx_eth_driver.c` | 15 | 15 | 297 | 297 | 373/373 | 7 |
| `pic32mz_eth_driver.c` | 15 | 15 | 299 | 299 | 381/381 | 7 |
| `ra6_eth_driver.c` | 16 | 16 | 280 | 280 | 428/431 | 9 |
| `ra8_eth_driver.c` | 16 | 16 | 280 | 280 | 428/431 | 9 |
| `rm57_eth_driver.c` | 15 | 15 | 448 | 448 | 404/404 | 8 |

## Runtime checks still open

Number of open checks by function; the exact lines are in `results.json`. An open check is not a known defect.

| File | Open checks |
| --- | --- |
| `core/bsd_socket.c` | `getaddrinfo` 2, `getsourcefilter` 3, `recvmsg` 11, `select` 1, `sendmsg` 4 |
| `core/tcp_fsm.c` | `tcpStateListen` 1 |
| `http/http_client_auth.c` | `httpClientFormatAuthorizationField` 13, `httpClientParseQopParam` 4, `httpClientParseWwwAuthenticateField` 5 |
| `http/http_server_auth.c` | `httpAddAuthenticateField` 1, `httpParseAuthorizationField` 9 |
| `http/ssi.c` | `ssiExecuteScript` 11, `ssiProcessEchoCommand` 7, `ssiProcessExecCommand` 7, `ssiProcessIncludeCommand` 8, `ssiSearchTag` 3 |
| `mibs/lldp_mib_impl_config.c` | `lldpMibGetNextLldpConfigManAddrEntry` 12, `lldpMibGetNextLldpPortConfigEntry` 2 |
| `mibs/lldp_mib_impl_local.c` | `lldpMibGetLldpLocChassisId` 1, `lldpMibGetLldpLocManAddrEntry` 1, `lldpMibGetLldpLocPortEntry` 2, `lldpMibGetLldpLocSysDesc` 1, `lldpMibGetLldpLocSysName` 1, `lldpMibGetNextLldpLocManAddrEntry` 12, `lldpMibGetNextLldpLocPortEntry` 2 |
| `mibs/lldp_mib_impl_remote.c` | `lldpMibGetLldpRemEntry` 5, `lldpMibGetLldpRemManAddrEntry` 1, `lldpMibGetLldpRemOrgDefInfoEntry` 8, `lldpMibGetLldpRemUnknownTLVEntry` 1, `lldpMibGetNextLldpRemEntry` 6, `lldpMibGetNextLldpRemManAddrEntry` 18, `lldpMibGetNextLldpRemOrgDefInfoEntry` 16, `lldpMibGetNextLldpRemUnknownTLVEntry` 9 |
| `mibs/lldp_mib_impl_stats.c` | `lldpMibGetNextLldpStatsRxPortEntry` 2, `lldpMibGetNextLldpStatsTxPortEntry` 2 |
| `netbios/nbns_client.c` | `nbnsProcessResponse` 1, `nbnsResolve` 4, `nbnsSendQuery` 11 |
| `ppp/ppp_debug.c` | `chapDumpPacket` 1, `ipcpDumpOptions` 20, `ipv6cpDumpOptions` 11, `lcpDumpOptions` 30, `papDumpPacket` 1 |
| `ppp/ppp_hdlc.c` | `pppHdlcDriverSendPacket` 25 |
| `ppp/ppp_misc.c` | `pppAddOption` 7, `pppSendConfigureAckNak` 6 |
| `snmp/snmp_agent_inform.c` | `snmpFormatGetRequestMessage` 1, `snmpFormatInformRequestMessage` 1 |
| `snmp/snmp_agent_object.c` | `snmpFindMibObject` 25, `snmpGetNextObject` 50, `snmpGetObjectValue` 20, `snmpSetObjectValue` 3 |
| `snmp/snmp_agent_trap.c` | `snmpFormatTrapMessage` 1 |

What blocks the larger ones:

- **`sendmsg`, `recvmsg`:** Eva cannot evaluate the "valid object pointer" check on a `void *`. The same fact on a
  `char *` is proved. This is a tool limit.
- **`http`, `ssi.c`:** the proof needs relations between a string's length and a position in it, which Eva loses.
- **`ppp`:** the invariants on option lists and on the send loop are not proved.
- **`snmp_agent_object.c`:** one pointer becomes imprecise across passes and opens most of the checks.
- **LLDP MIB files:** the search for the next table entry merges too many cases.
- **Unreached checks** (in `getaddrinfo`, `getsourcefilter`, `snmpFormat...Message`): counted as open.

## Termination

Every function was given the obligation to terminate, proved by WP.

| Outcome | Functions |
| --- | ---: |
| Proved | 390 |
| No claim made: the function waits for hardware or another event | 116 |
| Proved, if the PHY or switch callback is one of the modelled ones, which return | 108 |
| Goal not proved | 41 |
| Loop bound not proved | 26 |
| A called function has a contract that does not say it returns | 11 |
| Call through a function pointer | 10 |
| Time limit reached | 7 |
| **Total** | **709** |

These results assume that functions outside the file, C library functions and the PHY and switch callbacks return.
The functions concerned are listed per file as `returns_assumed` in `results.json`. Loops that poll a hardware
register end only if the hardware answers, so nothing is claimed for them.
Contradiction checks were not run on these termination proofs.
`webSocketShutdownConnection` can also be kept running by a peer that never stops sending.

## Not analysed

`a2fxxxm3_eth_driver.c` (17), `am243x_eth_driver.c` (22), `am64x_eth_driver.c` (22), `aps3_eth_driver.c` (15), `avr32_eth_driver.c` (14), `f28m35x_eth_driver.c` (13), `fm3_eth1_driver.c` (15), `fm3_eth2_driver.c` (15), `fm4_eth_driver.c` (15), `gd32f5xx_eth_driver.c` (15), `lm3s_eth_driver.c` (13), `mcimx6ul_eth1_driver.c` (15), `mcimx6ul_eth2_driver.c` (15), `mk7x_eth_driver.c` (17), `mpc5748_eth1_driver.c` (17), `mpc5748_eth2_driver.c` (17), `mpc5777_eth_driver.c` (17), `omapl138_eth_driver.c` (15).

They need register headers that were not found in public sources. The `avr32` fix is therefore by reading only.

## Assumptions

None of these is proved.

| Assumption | Where |
| --- | --- |
| A register read returns any value; DMA may change descriptors and buffers between driver calls | `work/model/drivers.h`, `work/ctx/driver_*.h` |
| PHY, switch and delivery callbacks leave the driver's own data alone | `work/model/drivers.h` |
| LPC175x, LPC176x, LPC178x: the ring index registers return the value software last wrote (6 `admit` clauses) | `work/specs/` |
| PIC32MX, PIC32MZ, RM57: physical addresses and the completion register designate the driver's own buffers and descriptors | `work/ctx/extra/` |
| Vendor interrupt-controller functions change nothing visible to the driver | default contracts |
| TCP sockets respect the invariants in the context, with queues of at most 3 items | `work/ctx/tcp.h` |
| File, socket, TLS and allocation functions may fail or succeed in any way within their contracts; files end; a successful receive returns at least one byte | `work/ctx/`, `work/model/` |
| SNMP: a `getNext` callback always moves forward | `snmpGetNextObject` |
| The caller's `sockaddr_storage` is 4-byte aligned | `work/ctx/core__bsd_socket.c` |

Interrupts and threads running at the same time are out of scope. CRAM-MD5 and other features disabled in the
profile are not covered.

## How far to trust the WP proofs

- **Contradiction checks** (`-wp-smoke-tests`) were run on every function that counts as complete thanks to WP, and on
  three that are not complete (`ssiSearchTag`, `httpClientParseQopParam`, `snmpFindMibObject`). All pass in the final
  versions. WP generated no such check for three trivial functions (`pppHdlcDriverDisableIrq`, `pppHdlcDriverTick`,
  `pppHdlcDriverUpdateMacAddrFilter`). The remaining WP results, all in incomplete functions, were not checked.
- **One contradiction was found and removed.** WP 33 gives every string literal the content 0. In
  `pppHdlcDriverReceiveAtCommand`, which compares a buffer with `"CLIENT"` and then `"SERVER"`, this made one path
  contradictory. The proof was discarded and redone with `work/model/opaque_memcmp.h`, which says nothing about the
  result of `memcmp`: 836/836 goals, 22/22 checks.
- **Memory model:** `Typed+Cast` is exact only for one-byte fields. For functions that read packet headers
  (`ppp_misc.c`, NetBIOS, `papDumpPacket`, `chapDumpPacket`) only proofs in the `Bytes` model are counted.

## Code findings

The fixes, with patch and regression script, are in
[`fixes/batch-1000-boundaries`](../../../../fixes/batch-1000-boundaries/README.md). Two of the reproduced ones are
controlled by the network peer: the PPP configure reply and the WebSocket close frame.

Not changed, for the maintainers to judge:

- `bsd_socket.h`: `struct sockaddr_storage` may be 2-byte aligned but is accessed through 4-byte fields.
- `web_socket.h`: the minimum `WEB_SOCKET_BUFFER_SIZE` of 128 is 3 bytes too small for the largest legal close frame.
- `ssi.c`: writes up to 3 bytes too many if `HTTP_SERVER_BUFFER_SIZE` is not a multiple of 4.
- `httpVerifyNonce`: a nonce count of `FFFFFFFF` wraps to 0.
- LLDP MIB: the next-address search compares one byte too many; the remote enabled-capabilities getter tests
  `supportedCap`; the configuration address getter reads its output before it is written.
- `ppp_hdlc.c`: the AT receive code drops a character when its buffer is full.
- Debug traces print absent HTTP fields with `%s` and NULL.

## Replay

From this folder, with Frama-C and the solvers on `PATH`. The drivers need the vendor headers; an existing copy is in
`../out-batch1000/sdk`.

```sh
python3 replay.py prepare /tmp/batch1000 ../out-batch1000/sdk
python3 replay.py eva /tmp/batch1000 http/http_server.c
python3 replay.py wp /tmp/batch1000 http/http_server.c httpReadStream
python3 replay.py termination /tmp/batch1000 3600
python3 replay.py tally /tmp/batch1000
```

GUI, after the matching run above:

```sh
python3 replay.py gui-eva /tmp/batch1000 http/http_server.c
python3 replay.py gui-wp /tmp/batch1000 http/http_server.c httpReadStream
```

`core/bsd_socket.c` takes about an hour in Eva; most other files take seconds to a few minutes.
