# Boundary checks found while proving the 1,000-function batch

The patch changes 20 files of the private copy `claude/CycloneTCP`. It is not reviewed or accepted.

## Reproduced with a test

| File | Defect | Repair |
| --- | --- | --- |
| `ppp/ppp_misc.c` `pppSendConfigureAckNak` | A Configure-Request above about 1,380 bytes makes the reply overflow its first buffer chunk. The peer controls it, before authentication. | Fail when the reply is not contiguous |
| `web_socket/web_socket_frame.c` | A close frame announcing more than 125 bytes is refused, but a second receive call then reads and writes past the buffer. The peer controls it. | Treat such a frame as a protocol error |
| `smtp/smtp_client_auth.c` | No limit on user name and password: overflow from 382 characters (LOGIN), 124+124 (PLAIN), 349 (CRAM-MD5) | `ERROR_INVALID_LENGTH` when the encoded line does not fit |
| `snmp/snmp_agent_object.c` `snmpGetObjectValue` | One byte written past the response for a large unsigned value, when DES support is disabled | Require one more free byte |
| `core/bsd_socket.c` `sendmsg` | Short `IPV6_PKTINFO` message read 12 bytes too far; second control message read at the wrong place | Check the right size; advance by the aligned length |
| `core/bsd_socket.c` `getaddrinfo` | NULL service with a node name (legal) dereferences NULL | Port 0 |
| `core/bsd_socket.c` `select` | Timeouts above 2,147,483 s overflow | Compute in `systime_t` |
| `core/bsd_socket.c` `getnameinfo` | Port swapped twice: 20480 instead of 80 | Swap once |

## Found by proof or by reading, not executed

| File | Defect | Repair |
| --- | --- | --- |
| `core/bsd_socket.c` `setipv4sourcefilter`, `setsourcefilter` | `MCAST_EXCLUDE` always rejected (`MCAST_INCLUDE` tested twice) | Test the right constant |
| `core/bsd_socket.c` `getsourcefilter` | Address family taken from the socket, not the group | Use the group |
| Drivers `avr32`, `efm32gg11`, `mpfsxxx_eth1`, `mpfsxxx_eth2`, `pic32ck`, `pic32cx`, `pic32cz` | Alignment buffer of 1,516 bytes for frames of up to 1,518 | Round its size up |
| Driver `mcf5225x` | Buffers lose up to 15 bytes to alignment but still receive full frames | 15 spare bytes each |
| `http/http_server.c` error and redirect pages | Message or URI length not checked against the 1,024-byte buffer | `ERROR_INVALID_LENGTH` |
| `http/http_server_auth.c` `httpAddAuthenticateField` | Error code returned as a length, so unwritten bytes are sent | Return 0 |
| `snmp/snmp_agent_trap.c`, `snmp/snmp_agent_inform.c` | Message and request identifiers overflow at `INT32_MAX` | Wrap to 0 first |
| `mibs/lldp_mib_impl_stats.c`, `mibs/lldp_mib_impl_remote.c` | Failed lookups reported as success with uninitialized values | Return the error |
| `ppp/ppp_hdlc.c` | `1 << 31` on a signed integer | `1U` |

## Replay

```sh
sh fixes/batch-1000-boundaries/run_regression.sh . /tmp/batch-1000-regression
```

15 scenarios, built with ASan and UBSan. On the original source the 11 defect scenarios fail and the 4 checks of
legal input pass. On the repaired source all 15 pass. The SNMP scenario is built with `SNMP_DES_SUPPORT=0` and the
CRAM-MD5 one with `SMTP_CLIENT_CRAM_MD5_AUTH_SUPPORT=1`.

Proof results: `proof/frama-c/codebase/batch-1000/REPORT.md`.
