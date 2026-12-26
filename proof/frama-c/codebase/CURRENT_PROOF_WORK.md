# Current proof continuation

User objective: continue investigating unproved functions. This is a recovery index, not a certificate for the whole tree. Each linked result is bound to its own recorded input hashes; later annotation changes do not recertify earlier checkpoints.

## Latest completed checkpoints

| Functions | Independent goals | Evidence and replay |
| --- | ---: | --- |
| ipv4IsTentativeAddr, ipv4GetAddrScope | 23 + 19 | [IPv4 classification](IPV4_CLASSIFICATION.md) |
| ipv4IsLocalHostAddr | 54 | [Local-host lookup](IPV4_LOCAL_HOST.md); one mixed-caller From row remains Unknown, with that clause separately validated over the full 127/8 range |
| webSocketRegisterRandCallback | 12 | [Global callback setter](WEBSOCKET_GLOBAL_CALLBACK.md); Typed+raw, reviewed no-direct-RTE exception, no assumed separation |
| ipv4GetPrefixLength | 24 | [Prefix length](IPV4_PREFIX_LENGTH.md); actual swapInt32 separately checked |
| ipv4CompPrefix | 65 | [Prefix comparison](IPV4_PREFIX_COMPARE.md); full size_t lengths, checked mask-to-modulo tactic, actual swapInt32 separately checked |
| ipv4IsOnLink, ipv4IsBroadcastAddr | 27 + 41 | [Subnet predicates](IPV4_SUBNET_PREDICATES.md) |
| modbusClientGetExceptionCode | 15 | [Exception getter](MODBUS_EXCEPTION_GETTER.md); self-aliasing output retained |

| mqttClientRegisterCallbacks | 14 | [MQTT callback copy](MQTT_CALLBACK_COPY.md); all ten TLS-enabled fields and self-copy |

| webSocketCheckStatusCode | 5 | [Status-code predicate](WEBSOCKET_STATUS_CODE.md); all 65536 uint16 inputs checked natively |

| ipv6ChangeAddrState | 6 | [IPv6 state change](IPV6_STATE_CHANGE.md); default no-hook profile, conditional writability |

[MQTT-SN GWINFO](MQTT_SN_GWINFO.md) remains unresolved: 37/41 independent goals, a packed flexible-array pointer-model warning, and one unknown dependency clause. Native checks do not replace these missing proofs.

[Callback-table removal](NET_CALLBACK_DETACH.md) remains open at 116/121 independent goals. All nine From clauses and 624816 native calls pass; ordinary and six-iteration unfolded supplemental caller replays timed out.

[IPv6 common prefix](IPV6_COMMON_PREFIX.md) remains open: Typed union warnings and allocation failure without an independent report; Region aborts in a string logic term. Caller diagnostics 21/22; From and 1048832 native calls pass.

[HTTP state setters](HTTP_STATE_CLOCK.md) pass 18 actual-body goals plus two clock-helper goals. Ordinary modular proofs remain 24/26 on timestamp initialization; all 58 selected caller properties, four target From clauses and 1572864 native calls pass.

[Timer and TCP persist initialization](PERSIST_TIMER_START.md): TCP caller 24 independent goals with checked callee closure; netStartTimer 13 actual-body goals in each profile, clock two. Caller properties 73/73, target From clauses eight, native calls 983040. Timer modular startTime initialization remains open.

[Timer-query bounds](TIMER_QUERY_BOUNDS.md): 36 actual-body goals and two clock helper goals pass; ordinary modular checks remain 42/44.

[Clock replay audit](CLOCK_BODY_FREEZE_AUDIT.md): explicit generated configuration/interface input hashes added and body/helper/dependency checks refreshed.

[FTP/SMTP state setters](MORE_STATE_CLOCK.md): 18 actual-body goals, two clock goals in each profile, 58 caller properties and 1572864 native calls pass. Ordinary modular proofs remain 24/26.

[NAT operational controls](NAT_OPERATION.md): 138 independent goals, 12 lock/helper goals, nine From locations and 1179654 native calls pass. natStop caller suffix-initialization checks remain open.

[NTS state setters](NTS_STATE_CLOCK.md): 9 actual-body goals, two clock goals, 29 caller properties and 786432 native calls pass. Ordinary modular proof remains 12/13.

[NAT rule removal](NAT_RULE_CLEAR.md): 45 independent goals, six caller goals, 199 selected properties, four From clauses, 12 helper goals and 1179666 native calls pass.

[NAT range forwarding](NAT_RULE_RANGE.md): 142 independent goals, 51 caller goals, 364 selected properties, eleven From clauses, 12 helper goals and 8060963 native calls pass.

[Single-port NAT wrapper](NAT_RULE_SINGLE.md): 166 actual-body goals, modular 39/43, 51 caller goals, 337 selected properties, eleven wrapper From clauses, 154 range/lock helper goals and 8060963 native calls pass.

[NAT public-interface setter](NAT_PUBLIC_INTERFACE.md): 74 independent goals, 33 caller goals, 135 selected properties, four From clauses, 12 helper goals and 5382 native calls pass.

[NAT session expiry](NAT_TICK.md): 72 actual-body goals, two clock goals, 31 caller goals, 130 selected properties and 786437 native calls pass. Ordinary modular proof remains 73/76.

[NAT session selection](NAT_SESSION_SELECT.md): 67 actual-body goals, two clock goals, 27 caller goals, 173 selected properties and 5898256 native calls pass. Ordinary modular proof remains 71/72.

[NAT deinitialization](NAT_DEINIT.md) remains open at 30/34 independent goals; Region aborts. Caller 6/6 supplemental goals and 56 selected properties, two From clauses, 12 lock/helper goals and 138496 native calls pass, retained with structure-to-byte model warnings.

[Five client timeout predicates](CLIENT_TIMEOUT.md): 60 actual-body goals, ten clock-helper checks across five profiles, 30 caller goals, 175 selected properties and 15728660 native calls pass. Ordinary modular proofs remain 70/75.

[SNTP timeout/retransmission](SNTP_TIMEOUT.md): 34 actual-body goals, two clock goals, 11 caller goals, 67 selected properties and 5242880 native calls pass. Ordinary modular proof remains 36/37.

[WebSocket state/time/substate resets](WEBSOCKET_STATE_CLOCK.md): 17 actual-body goals, two clock goals, seven caller goals, 43 selected properties and 786432 native calls pass. Ordinary modular proof remains 20/21.

[PPP FSM state store](PPP_STATE.md): four independent goals, six caller goals, 22 selected properties, one From clause and 196608 native calls pass below INFO tracing; logging-enabled branch remains open.

[PPP restart-zero callbacks](PPP_ZERO_CLOCK.md): 27 actual-body goals, six clock-helper checks across three profiles, 15 caller goals, 96 selected properties and 2359296 native calls pass. Ordinary modular proofs remain 36/39; INFO tracing remains open.

[NAT forwarding-rule lookup](NAT_RULE_MATCH.md): 96 independent goals, 33 caller goals, 369 selected properties, one From clause and 7864328 native calls pass, with exact earliest-match and short-circuit/prefix requirements.

[NAT session lookup](NAT_SESSION_MATCH.md): 179 independent goals, one From clause and 11010056 native calls pass. Combined caller accepted: False.

[DHCP elapsed-time helpers](DHCP_ELAPSED.md): 43 independent goals, 47 actual-clock-body goals, eight clock/swap helper checks, 14 caller goals, 68 selected properties, two target From clauses and 5898248 native calls pass.

[MQTT-SN short-topic predicate](MQTT_SN_SHORT_TOPIC.md): all 19 independent and nine caller goals pass; 47/48 selected properties, From remains Unknown due conservative strlen suffix dependencies, isolated by matched allocation-size controls. Native 2163206 calls pass.

[MQTT-SN topic removal](MQTT_SN_DELETE_TOPIC.md): all 34 independent goals pass; two From clauses and caller replay remain open. Native 1115140 calls plus two separate zero-table controls pass; GCC-compatible zero-array parse validates the empty fallback.

[MQTT raw-data serialization](MQTT_SERIALIZE_DATA.md): 30/35 independent goals, caller/model gaps open; four From clauses and 6416898 native calls pass, plus two separately classified outside-precondition wrap failures.

[MQTT-SN name lookup](MQTT_SN_NAME_LOOKUP.md): 119 independent goals and 2628620 native calls pass; caller closure and search dependencies remain open (baseline four Valid/one Unknown; separate predefined control Unknown). Two additional empty-profile native calls pass.

[NDP option validator](NDP_CHECK_OPTIONS.md): 41/42 independent and 18/19 caller goals; Typed address bridge open, Region aborts. Two From clauses, twelve Eva caller assertions and 1572872 native calls pass.

[NDP option lookup](NDP_GET_OPTION.md): 50/55 independent and 9/11 caller goals; Typed representation/return posts open, Region aborts. Two From clauses, fourteen Eva caller assertions and 4456454 native calls pass.

[LLDP MSAP comparison](LLDP_MSAP_COMPARE.md): 55/82 independent and 6/45 caller goals; byte-model/Why3 translation gaps remain. Three From clauses and 2883588 native calls pass; concrete mismatch dependency control passes.

[WebSocket hex encoder](WEBSOCKET_HEX_ENCODE.md): 65 independent and 35 caller goals pass; one private-table From clause open. Native 82179 calls pass.

[BSD first ancillary header](BSD_FIRST_HEADER.md): 15/17 independent and 4/5 caller goals, pointer-model gap open. All three From clauses, twelve Eva assertions and 589843 native calls pass. Region aborts.

[DHCPv6 relay defaults](DHCPV6_RELAY_DEFAULTS.md): 40/41 independent and 10/10 caller goals, union-model/whole-address initialization gap open. Four ordinary From locations and all five in unrolled control pass; native 157977 calls.

[Buffer range lookup](BUFFER_AT.md): 25/39 independent goals; Typed/Why3/flexible-array and From gaps remain. Nineteen Eva caller assertions and 1901572 valid native calls pass; two separate wrap controls explain the retained nonwrap requirement.

[NTS port record](NTS_PORT_RECORD.md): 28 independent goals accepted, three From clauses, 12 caller goals/90 selected properties and 1310719 native calls pass. Combined caller remains qualified by word/byte alias modeling. Two 258-child Qed splits audited.

[NTS negotiation records](NTS_NEGOTIATION_RECORDS.md): 64 independent goals accepted, ten From clauses, 23 caller goals/248 selected properties and 4456450 native calls pass. Combined caller retains signed-flag/byte alias model qualification.

[DHCP option lookup](DHCP_GET_OPTION.md): 60/61 independent goals, packed-pointer identity open. Twelve caller goals/126 properties, two From locations, fifteen Eva assertions and 4456933 native calls pass. Region aborts.

[Peer-address copies](PEER_ADDRESSES.md): 46/48 independent goals, union initialization open; caller 16/18 with self-copy checks open. Nine From locations and 1769486 native calls pass; Region aborts.

[CoAP header setters](COAP_HEADER_SETTERS.md): 35/40 independent goals, packed/bit-field mapping open. Six From locations and 1712146 native calls pass; caller limitations retained.

[TCP option lookup](TCP_GET_OPTION.md): 71/76 independent goals, identical SMT-only residue. Ten caller goals/211 properties, two From locations, fifteen Eva assertions and 7340035 native calls pass. Packed/flexible-array/bit-field limitations remain.

[LLDP management locks](LLDP_LOCKS.md): ten independent goals, two actual no-RTOS helper frame goals, twelve caller goals/36 properties and 3076 native calls pass. Only no-effects stub-backend behavior is certified; other RTOS/synchronization behavior remains open.

[WebSocket receive-readiness](WEBSOCKET_RX_READY.md): 25 independent and eleven actual SDK helper goals, four From clauses and 393476 native calls pass. Caller nine goals/62 properties pass with a Typed union warning in read-only TLS setup; combined acceptance remains false. TLS enabled, DTLS disabled.

[PAP/CHAP abort resets](PPP_AUTH_ABORT.md): twenty independent goals, six caller goals/72 properties, six From locations and 2359298 native calls pass below INFO tracing. Logging-enabled branches retained and explicitly open.

[Multicast-entry deletion](SOCKET_GROUP_DELETE.md): 4/5 independent goals; whole-address initialization and Typed union model remain open. Seven caller goals/25 properties, one From location and 2359298 corrected native calls pass. Default four-slot formal profile; zero-slot native control.

[HTTP extension comparison](HTTP_EXTENSION.md): 28 independent WP goals pass under existing libc assumptions; From and one caller goal remain open (9/10). Sign-partitioned allocation controls isolate the strlen suffix dependency gap. Native2097156 calls and three separate scalar projections pass.

[HTTP percent decoder](HTTP_PERCENT_DECODE.md): 122/126 independent, 20/23 caller goals; loop preservation/errno frame and three From locations open. Native2097159 valid calls plus separate forward-overlap ASan counterexample. No executable fix.

[PPP lifecycle callbacks](PPP_TRACE_CALLBACKS.md): five empty-body profiles accepted below INFO, five independent frame goals with reviewed no-RTE exceptions, twenty caller goals/seventy properties, five assigns-nothing rows and 7700 native calls. INFO logging remains open.

[FTP fixed replies](FTP_FIXED_REPLIES.md): NOOP/SYST each8/11 independent, each6/8 caller goals; strcpy postconditions and one From location each remain open. Native18434 calls; complete/partial/library copy controls retained.

[MQTT-SN PUBREC](MQTT_SN_PUBREC.md):34/38 modular and28/31 actual-swap-body goals; packed word mapping remains open. Caller10/12,103 Valid/two Unknown; all three From locations and helper From pass after full-domain call partitioning. Native2949124 calls.

[MQTT-SN identifier replies](MQTT_SN_ID_REPLIES.md): each34/38 independent and10/12 caller goals; packed word/init gaps remain. Nine target From locations pass; native8847372 calls.

[BSD IPv4 flag getters](BSD_IPV4_FLAG_GETTERS.md): each39 independent goals, actual errno helper4, caller42goals/216properties, fifteen target From locations, native12386310 calls. Default empty errno hook only; IPv4-disabled formal parsing blocked by unrelated NBNS annotation.

[BSD IPv6 flag getters](BSD_IPV6_FLAG_GETTERS.md): 6 functions, each39 independent goals; actual errno helper4, caller84goals/432properties, 30 target From locations, native24772620 calls. Default empty errno hook and feature-enabled profile.

[Additional BSD flag getters](BSD_MORE_FLAG_GETTERS.md): 6 functions, each39 independent goals; actual errno helper4, caller84goals/432properties, 30 target From locations, native24772620 calls. Default empty errno hook and feature-enabled profile.

[BSD byte-valued option getters](BSD_BYTE_GETTERS.md): 6 functions, each36 independent goals; actual errno helper4, caller84goals/426properties, 30 target From locations, native8257548 calls. Default empty errno hook and feature-enabled profile.

[BSD numeric getters](BSD_NUMERIC_GETTERS.md): six functions204 independent goals; actual errno helper4, caller88goals/418properties,26 target From clauses, native2322444 calls. Four keep-alive getters preserve length; two buffer getters set it to4. Full field domains and C conversions retained.

[BSD type/error getters](BSD_TYPE_ERROR_GETTERS.md):84 independent goals, actual errno helper4, caller25goals/148properties, eleven target From clauses, native602116 calls. Unknown type fallback and return-before-error-clear verified.

[BSD timeval getters](BSD_TIMEVAL_GETTERS.md):104 independent goals, actual errno helper4, caller34goals/168properties, twelve target From clauses, native516100 calls.

[BSD TCP MAXSEG getter](BSD_TCP_MAXSEG.md):58 independent goals, actual helpers16, caller15goals/93properties, four From clauses, native11010050 calls.

[bsd-flag-setters](BSD_FLAG_SETTERS.md):357 independent goals, actual helpers16, caller84goals/588properties,28 From clauses, native9031694 calls.

[bsd-more-flag-setters](BSD_MORE_FLAG_SETTERS.md):341 independent goals, actual helpers16, caller84goals/574properties,28 From clauses, native9031694 calls.

[bsd-byte-setters](BSD_BYTE_SETTERS.md):168 independent goals, actual errno helper4, caller72goals/360properties,24 From clauses, native2064396 calls.

[bsd-keepalive-numeric-setters](BSD_KEEPALIVE_NUMERIC_SETTERS.md):142 independent goals, actual errno helper4, caller38goals/232properties,16 From clauses, native1376264 calls.

[bsd-multicast-interface-stubs](BSD_MULTICAST_INTERFACE_STUBS.md):50 independent goals, actual errno helper4, caller16goals/94properties,8 From clauses, native26134 calls.

[bsd-timeval-setters](BSD_TIMEVAL_SETTERS.md):184 independent goals, actual helpers52, caller26goals/360properties,12 From clauses, native9289740 calls.

[bsd-scalar-helper-setters](BSD_SCALAR_HELPER_SETTERS.md):70 independent goals, actual helpers123, caller24goals/164properties,8 From clauses, native1634308 calls.

[bsd-send-buffer-setter](BSD_SEND_BUFFER_SETTER.md):76 independent goals, actual helpers79, caller16 goals/136 valid properties plus4 unreachable excluded, five target From clauses, native4644867 calls.

[bsd-receive-buffer-setter](BSD_RECEIVE_BUFFER_SETTER.md):96 independent goals, actual helpers123, caller19 goals/148 valid properties plus7 unreachable excluded, six target From clauses, native4644867 calls.

[bsd-keepalive-toggle](BSD_KEEPALIVE_TOGGLE.md):144 independent goals, actual helpers101, caller18 goals/158 valid properties plus2 unreachable excluded, ten target From clauses, native1003525 calls.

[bsd-bind-device](BSD_BIND_DEVICE.md):164 independent goals under external strncmp; caller67/72,4 From unknown; native5505034 valid-input calls plus excluded NULL/zero UBSan case. Remains unregistered.

[socket-keepalive-rx](SOCKET_KEEPALIVE_RX.md):146 independent goals,70 callee goals,23 caller goals/199 valid properties,12 target From clauses, native2064393 calls.

[ip-prefix-dispatch](IP_PREFIX_DISPATCH.md):41/42 modular goals; IPv6 helper45/49, union/memcmp gaps; caller6/8; all three From clauses covered using separate full-length control; native853348+2. Not registered.

[lcp-ignored-packets](LCP_IGNORED_PACKETS.md):four independent goals,ten caller goals/46 valid properties,two From clauses,native18440 calls. Constant-success below INFO; logging remains open.

[net-random-wrappers](NET_RANDOM_WRAPPERS.md):174 independent goals and232 helper goals pass;word reviewed;range dependency clauses remain open.Native69123 calls.

[net-random-data](NET_RANDOM_DATA.md):70+18 complete independent replay goals;118 bit-helper and12 lock goals;caller/dependency review remains open.Native168981 calls.

[multicast-random-delay](MULTICAST_RANDOM_DELAY.md):216 independent goals and220 helper goals per profile;32 caller goals/206 reachable Valid properties;18 target/helper From clauses; native53082 calls. Both wrappers reviewed.

[Auto-IP address](AUTO_IP_ADDRESS.md):47/48 independent;151 helper goals;11/12 caller goals and91/92 properties;7 From clauses valid;72,704 native calls. Byte-order range proof remains open.

[Table initializers](TABLE_INITIALIZERS.md): each6/10 independent;12 total caller goals and87 selected properties;6 From clauses valid;9,219 native calls. Typed byte mapping open; Region aborts.

[CoAP resource lookup](COAP_RESOURCE_LOOKUP.md):49/49 independent;13/15 caller goals;90 Valid,3 Unknown,3 partial properties;44,292 native calls. Caller exact-pointer assertions and From remain open.

[NTS-KE timeout](NTS_KE_TIMEOUT.md):13 independent goals,1 actual-clock goal,5 caller goals/38 Valid properties,1 valid From clause,196,612 native calls. Reviewed in the no-RTOS profile.

[NTS NTP-phase timeout](NTS_NTP_TIMEOUT.md):43 independent goals,10 actual-helper goals,8 caller goals/73 Valid properties,6 valid target/helper From clauses,294,917 native calls. Reviewed in the no-RTOS profile.

[Ethernet CRC](ETHERNET_CRC.md): slow31/34, fast20/24 independent; all23 caller goals pass; variable-length From open, bounded fixed-length From valid;151,048 native calls. Remains unreviewed.

[LLDP port address](LLDP_PORT_ADDRESS.md):78/79 independent,18/18 caller goals,117 Valid properties;multiport From and union initialization remain open;393,219 native calls.

[Multicast-group creation](SOCKET_GROUP_CREATE.md):51/52 independent for one/four groups,13/14 caller goals,5 valid From clauses,259,081 native calls. Union initialization and caller aggregate equality remain open.

[MIB-II group defaults](MIB2_GROUP_DEFAULTS.md):three reviewed targets;32 independent goals,21 caller goals/140Valid properties,8 valid From clauses,9,219 native calls.

[SNMP parameter copying](SNMP_PARAMETER_CLONE.md):33/38 independent,12/12 caller goals/95Valid properties,7 valid From clauses,15,362 native calls. Refined arbitrary-global caller retained; target remains unreviewed.

[WebSocket UTF-8 checker](WEBSOCKET_UTF8.md):143/143 Typed goals,30 caller goals/249 Valid properties,5 valid From clauses,11,960,068 native calls plus one alias-model counterexample. Full mixed-alias proof remains open; disjoint caller accepted.

[NetBIOS name parser](NBNS_NAME_PARSER.md):167/180 independent,20 caller goals/269 Valid properties,4 valid From clauses,511,491 valid native calls plus an excluded wrap counterexample. Byte-parameter control180/180; original packed API remains open.

[UDP callbacks](UDP_CALLBACKS.md):70/71 registration,62/64 removal;9 From clauses validate;524,970 native calls. Pointer checks and caller closure remain open.

[NetBIOS name comparator](NBNS_NAME_COMPARE.md):149/172 independent,20 caller goals/300 Valid properties,2 From clauses,1,419,274 native calls plus an excluded wrap counterexample. Byte-pointer control172/172; original packed API remains open.

[Network name setters](NET_NAME_SETTERS.md):48/50 and47/50 independent;12 actual lock goals;56,840 native calls. Libc postcondition/dependency controls close their goals only under unadopted stronger assumptions.

[MQTT-SN DISCONNECT parser](MQTT_SN_DISCONNECT.md): 51/55 independent, 42/45 with actual swap, 10/12 caller goals; packed word/init gaps remain. Five target From clauses pass; 2,949,127 native calls.

[MQTT-SN DISCONNECT handler](MQTT_SN_DISCONNECT_HANDLER.md): 24/25 modular, 51/53 actual parser independent; actual caller 9/9 and156 selected Valid with helper2/2. Three From clauses, 1,966,085 native calls pass. Context accepted; independent packed-read gaps remain.

[MLD group matching](MLD_GROUP_MATCH.md): 32/44 independent, 6/17 caller; two From Valid/one Unknown. Libc logic/Typed gaps and pruned caller paths remain; no model adopted. Native2,359,300.

[FTP root stripping](FTP_ROOT_STRIP.md): each27/29 independent,17/18 caller goals; strlen scalar-return initialization, dependencies and merged caller initialization remain open. Native1,354,564 calls; no model adopted.

[FTP root membership](FTP_ROOT_MEMBERSHIP.md):50/52 independent,15/25 caller goals; string-return initialization, zero-count model and dependencies remain open. Native2,333,764 calls; no model adopted.

[MIB spin-lock setters](MIB_SPIN_SETTERS.md):four targets14/14 WP but Typed union warnings remain; each caller11/11,48Valid with actual helper20/20 and16 total From rows. Qualified contexts accepted; native4,195,092 calls.

[MIB OID encoders](MIB_OID_ENCODE.md):three wrappers22/22 modular; actual helper85/90 and unfolded actual contexts10/11 remain open.24 From rows valid; native2,360,028 calls.

[NetBIOS name encoder](NBNS_NAME_ENCODE.md):170/183 ordinary goals; Typed false source-frame property refuted by native self-alias. Eva355Valid96Dead5Unknown; context timeout; native907,402 calls.

[IPv6 MIB spin setter](IPV6_MIB_SPIN.md):enabled14/14 WP with union model open, qualified caller11/11 and helper20/20. Disabled2/2 independent and2/2 caller proved. Native1,310,918 calls.

[MIB counter getters](MIB_SPIN_GETTERS.md):five targets7/7 WP with union model open; qualified callers6/6 and29Valid each,10 From rows. Disabled IPv6 getter2/2 independent and2/2 caller proved. Native2,556,120 calls.

[MIB OID decoders](MIB_OID_DECODE.md): all modular caller goals pass; actual helper and variable read-prefix dependencies remain open. Native6,488,910 calls.

[PPP frame header](PPP_FRAME_HEADER.md):59/59 source goals; qualified context17/17,637Valid,3From. Typed false-frame alias control prevents independent acceptance. Native2,490,378 calls.

[IPv4 host setters](IPV4_HOST_SETTERS.md): two functions independently proved at capacities1and4; readonly no-RTOS lock contracts revalidated. Native2,883,756 calls; mDNS-enabled path remains open.

[LLDP TLV extraction](LLDP_TLV_EXTRACT.md): wrapper23/23, actual Next59/71; contexts26/30 and21/25,12FromValid; native2,031,624calls. Padding contract corrected; packed-header model remains open.

[LLDP management-address decoder](LLDP_MGMT_DECODE.md):28/40 independent, original10/20combined; partitionedEva2148Valid,895assertions,3From. Typed alias counterexample; native2,625,671calls. Remains unreviewed.

[Trace profiles](TRACE_NOOPS.md): LLDP error handler registered at low tracing; three MQTT-SN functions proved only in supplementary trace0 profile, defaultDEBUG remains open.19,984low-trace native calls; enabledPINGREQ length0 unterminated input triggers ASan as expected.

[WebSocket global initialization](WEBSOCKET_INIT.md):5/9 independent, byte/structure mapping open;4/4 supplemental goals,25Valid properties,2FromValid and3,073native calls. Separate memset conversion-model counterexample recorded; no model changed.

[LLDP MIB mutex wrappers](LLDP_MIB_LOCKS.md): both registered;14independent,12actual helper and12supplemental goals,64Valid caller properties,3,078native calls. LLDP MIB profile now enables its actual LLDP dependency.

[MQTT fixed-header serialization](MQTT_HEADER_ENCODE.md):101/116 independent,24/29RTE;18/22 supplemental goals;4FromValid1Unknown;1,108,524native calls. Full input ranges and position/output aliases retained; packed-memory effects remain open.

[MQTT fixed-header decoding](MQTT_HEADER_DECODE.md):46/77 independent,31/54RTE;four loop-bound/variant goals pass.2,748Valid stated-context properties and1,128,707native calls; direct SIZE_MAX-cursor wrap and partial alias/error effects recorded. Full contract remains open.

[SNMP MIB temporary-record resets](MIB_TEMP_RESET.md): 28/72 independent; 36/36 supplemental goals, 190 Valid properties, ten From clauses and 18,438 native calls. All six remain unreviewed because independent byte/structure obligations are open.

[MIB uptime getters](MIB_UPTIME.md): 24/24 independent modular goals and 18/18 with actual clock body; union warnings keep both unreviewed. 4,162 Valid caller properties, four From clauses and 786,558 native calls.

[Logical-interface traversal](NIC_LOGICAL.md): enabled 34/44 independent and 15/26 supplemental; 3,538,948 native cases. Bounded cycles and unread fields preserved. Supplementary VLAN-disabled identity branch passes 2/2 plus 1,280 native calls. Default remains unreviewed.

[Event-backed context deinitialization](EVENT_DEINIT.md): three functions at 11/16 independent each; 18/18 supplemental goals, 87 Valid properties, three From clauses, actual no-RTOS helper checked and 13,830 native calls. All remain unreviewed.

[Conditional CoAP observer clearing](COAP_OBSERVER_CLEAR.md): 9/15 full independent, 6/6 supplemental and 48 Valid properties; inactive specialization 9/9 including RTE. 786,531 native calls; inactive read-only/unwritten storage preserved. Full function remains unreviewed.

[CoAP observer creation](COAP_OBSERVER_CREATE.md): 33/62 independent, 6/9 supplemental; empty-count specialization 97/97 plus actual clock 2/2. 368,643 native calls, conditional token-copy diagnostics and alias order retained. Full function remains unproved.

[CoAP observer lookup](COAP_OBSERVER_LOOKUP.md): 50/80 independent, 13/15 supplemental; inactive specialization 79/79 WP with From Unknown; actual IP helper 31/35. 3,870,981 native calls. Full function remains unproved.

[CoAP token-generation memory effects](COAP_TOKEN_GENERATION.md): 17/18 independent, 218 helper goals pass; readonly zero-length callee precondition corrected and18/18 rechecked. Partitioned callers478Valid/3FromUnknown;303,106native calls. Full wrapper remains unproved.

[CoAP header-setting wrappers](COAP_HEADER_WRAPPERS.md): 100/100 modular goals; actual setters remain19/23 or23/25. Code callers complete with model qualification; type postcondition remains open.21From instances and2,568,231native calls pass.

[MIB string decoding](MIB_STRING_DECODE.md): general55/83and11/14; all conditional loop goals pass. Empty octet79/79and actual-body string99/99; general caller closure retains one OID postcondition each.14From instances and4,028,262native calls pass.

[MIB string encoding](MIB_STRING_ENCODE.md): general47/61octet and22/22modularstring; helper closure open. Empty57/57with2From clauses.9,575,688native calls pass.

[MIB object identifiers](MIB_OBJECT_IDENTIFIER.md): round-trip defect48→1,8→40,192/512mismatches; executable C unchanged. General104/138and74/108; empty219/219.18general/1emptyFrom instances,10,043,442behavior checks and1,024counterexample calls.

[OID encoder closure](OID_ENCODE_CLOSURE.md): actual helper95/95including21RTE; three wrappers22/22each now independently reviewed.24From clauses and2,360,028native calls pass. Unfolded combined helper post remains Unknown, separately proved independently.

[OID decoder closure](OID_DECODE_CLOSURE.md): actual helper136/136including30RTE; Index/Port scalar-return initialization and variable read-prefix dependencies remain open.6,488,910native calls pass.

[MIB MAC/physical addresses](MIB_MAC_ADDRESS.md):351early-error WP goals, four no-write clauses and8,122,375native calls. General functions and Typed union qualification remain open; production contracts unchanged.

[EUI-64 setter](NET_EUI64.md):29/30 independent goals,12/12 helpers,91/91 partitioned caller goals and524,295native calls. Whole-union initialization and Typed model qualification remain open.

[MIB IP comparison](MIB_IP_COMPARE.md): 43/51 general goals, 28/28 length-only goals, four From clauses and 3,342,398 native calls. General payload-cast proof remains open.

[MQTT string serialization](MQTT_STRING_ENCODE.md): 64/71 general goals, all 15 direct RTE checks, 41/41 rejection-path goals, six From locations and 6,421,512 native calls. Copy-model obligations remain open; two separate invalid-extent wrap probes fail under sanitizers.

[MIB IPv4/IPv6 serialization](MIB_IP_ADDRESS.md): three complete specialized proofs; IPv4 encoding 92/95. All 92 combined caller goals and 12,419,083 native calls pass. General contracts remain unchanged and unproved.

[MIB IP dispatch](MIB_IP_DISPATCH.md): 1,084 independent scoped goals, 45 caller goals, three From clauses and 15,554,575 native calls pass. Both general functions remain unproved.

[MAC setter](NET_MAC.md): actual conversion body118/124, all47 RTE; caller221/223,13 From and530,949 native calls pass. Copy/byte-model gaps remain; no general acceptance.

[Address getters](NET_ADDRESS_GETTERS.md): each zero-count scope86/87, all60 RTE combined;750 caller goals,18 From and623,114 native calls pass. Both general functions remain unproved.

[MIB interface counts](MIB_IF_NUMBER.md): each11/11 under explicit private-state contracts;8 caller goals,4 From and917,634 native calls pass. Typed union warning prevents general acceptance.

[Link-state setter](NET_LINK_STATE.md): general2/13;unchanged scope24/24including9RTE,7 caller goals and262,177 native calls. Checked unreachable-branch composition retained; actual event dispatch remains open.

[Ping initialization](PING_INIT.md): baseline5/13,actual-body14/23 including3directRTE;6 caller goals,1From and2,305 native calls pass. Memset cast/frame/value obligations remain open; Region abort retained.

[DNS deletion](DNS_DELETE.md): source36/36 including11RTE; actual UDP helper62/64. Eight From rows and524,772 native calls pass; caller quantifiers and combined wall timeouts remain open.

[DHCPv6 server identifier](DHCPV6_SERVER_ID.md): general17/22 including9directRTE; mismatch22/22,actual swap2/2. Two scoped From rows and397,957 native calls pass. Memcmp and combined flexible-array obligations remain open.

[MIB-II IPv4 counters](MIB2_IP_COUNTERS.md):16 getters,176 independent goals,64 caller goals,32 From clauses and7,079,440 native calls pass. Typed union warnings remain; Region diagnostics abort.

[MIB-II ICMP counters](MIB2_ICMP_COUNTERS.md):26 getters,286 independent goals,104 caller goals,52 From clauses and11,930,074 native calls pass. Typed union warnings remain; Region diagnostics abort.

[TCP RTT calculation](TCP_COMPUTE_RTO.md):78 source goals including53RTE,actual clock2/2; canonical24,mixed27 and partitioned68 caller goals pass.25 partitioned From rows and2,380,034 native calls pass. Registered in no-RTOS/low-trace profile; mixed return From remains Unknown.

[TCP send window](TCP_SEND_WINDOW.md):105 independent goals including76RTE,clock2/2,target-only caller19/19,nine From and2,266,498 native calls pass. Full caller flexible-array/initialization translation remains open; no production contract change.

[TCP receive window](TCP_RECEIVE_WINDOW.md):general39/41,no-send59/59including39RTE,22caller goals,oneFrom and2,102,108native calls pass. Checked unreachable-send composition retained; acknowledgment-send chain open.

[FTP passive port](FTP_PASSIVE_PORT.md):135 independent goals including73RTE,actual bit helper121/121,52 mixed and141 partitioned caller goals,272643 native calls pass. Variable-bound From and standard-runner integration remain open. No production changes.

[MIB established TCP counters](MIB_TCP_ESTABLISHED.md):106 independent goals including44RTE,30caller goals,12From and281092 native calls pass. Typed union warnings remain; Region aborts. Production sources unchanged; neither registered.

[TCP SYN check](TCP_CHECK_SYN.md):general29/33,no-send44/44including29RTE,target-only caller3/3,51callerpreconditions,oneFrom and131838native calls pass. Full caller flexible-array translation and send chain remain open; production unchanged.

[TCP reset sender](TCP_RESET_SEGMENT.md):general13/16,no-send21/21including13RTE,fullcaller4/4,16callerpreconditions,oneFrom and131068native calls pass. Transmission remains open; production unchanged.

[TCP sequence check](TCP_CHECK_SEQ.md):general48/50includingall47RTE,no-send71/71,target-only3/3,50callerpreconditions,oneFrom and2101252native calls pass. Full caller flexible-array translation and transmission remain open; production unchanged.

[TCP SACK update](TCP_SACK.md):general81/93,no-copy92/92,22 mixed and72 partitioned caller goals,2293765 native calls. Copy modeling and raw caller status qualifications remain; production unchanged.

[TCP retransmission](TCP_RETRANSMIT.md):pre-allocation251/251including118RTE,38caller goals,oneFrom and327684native calls. Excluded-suffix union/flexible-array warnings retained; active transmission open. Production unchanged.

[TCP fast recovery](TCP_RECOVERY.md): three wrappers close 117 independent goals; merged helper closure 368/368. Caller 7 full, 11/3 target-only, eight distinct dependencies, 2753541 native calls and five negative posts pass. Active transmission and two full caller translations remain open; production unchanged.

[TCP events](TCP_EVENTS.md): zero-mask771/771 (191/191 without switch splitting),132 runtime properties,fullcaller8/8,524291native calls. General signaling exposes a concrete signed/unsigned alias counterexample to Typed WP, including false full163/163 proof; native/Eva agree on changed field. Production/model unchanged; general unreviewed.

[TCP state transitions](TCP_CHANGE_STATE.md):49/49independent,mergedhelper240/240including139RTE,fullcaller20/20,fiveFrom,786436native calls,two negative controls. Zero-mask scope; general signaling remains open. Production unchanged.

[TCP option insertion](TCP_ADD_OPTION.md):general44/50,rejection74/74including28RTE,two target-only2/2 callers,all16offset partitions49assertions,2968837native calls. Copy/layout and full caller translation remain open; production unchanged.

[TCP Nagle](TCP_NAGLE.md):200/200independent including104RTE,fullcaller29/29,threeFrom,1359882native calls. Exact reused helper checked separately; merged391goal attempt wall-timeout/no report. Sending/signaling remain open; production unchanged.

[TCP ACK early returns](TCP_CHECK_ACK.md):237/237including135RTE,three explicit target9/9 contexts,786435native calls. Broad85/85target report retains unvalidated caller statuses; fullcaller flexible-array abort. Actual keepalive enabled/reset checked; active processing open. Production unchanged.

[Duplicate SYN lookup](TCP_DUPLICATE_SYN.md):single82/82including51RTE withTypedunionqualification,empty80/80/fullcaller9/9,scoped1638403native plus262144IPv6diagnostics. General traversal/IPv6 and fullsinglecallertranslation open; production unchanged.

[SYN queue release](TCP_FLUSH_SYN.md):empty27/27/full8/8,single24/25,actualbody27/28/fullcaller11/11. Ownership model remains open; stack/interior negatives rejected.131074scoped+196608multi nativecalls/655361actualfrees. Production unchanged.

[Empty retransmission queues](TCP_EMPTY_RETRANSMIT.md):flush34/update103/helper4=141/141including71RTE,fullcaller23/23,fourFrom,262146nativecalls. Actualfield-leveltimerhelperchecked;activequeuesopen. Productionunchanged.

[TCP event waiting](TCP_WAIT_EVENTS.md):63/63zero-mask goals,25/25actualhelpers,eightFrom,2097153waitcalls+2097153helpercalls. Nonzero signaling/model remains open. Production unchanged.

[Multipart buffer read/write](BUFFER_TRANSFER.md):120/120no-copy goalsincluding62RTE,mixedtarget20/20withcallerprefixpreconditionsopen,emptytarget16/16,1179652scoped+131072activenativecalls. FullcallerFAMabort,activecopyopen;productionunchanged.

[Multipart copy](BUFFER_COPY.md):116/116invalid-destinationgoalsincluding70RTE,mixedtarget9/9withprefixpreopen,emptytarget7/7,1179650scoped+131072activenativecalls. FullcallerFAMabort,activecopyopen;productionunchanged.

[TCP listening](TCP_LISTEN.md): 58/58 zero-mask goals, exact reuse of 240/240 state/event helper goals, full caller 12/12, nine From clauses, 786435 native calls. Merged family wall timeout retained; nonzero signaling open; production unchanged.

[Borrowed buffer clearing](BUFFER_CLEAR.md): 149/149 goals including 73 RTE; three target-only contexts 17/17 each, nonempty address/length From clauses open, empty From clauses valid; 1179650 native calls. Full caller FAM abort; production unchanged.

[UDP/raw event updates](DATAGRAM_EVENTS.md): 56/56 each including 35 RTE each; full caller 6/6, 14 assertions, 48 target preconditions, two From clauses; 524290 native calls. Zero-mask scope only, production unchanged.

## Active batch

Next: socketRegisterEvents, composing checked TCP/UDP/raw zero-mask event helpers and actual no-RTOS locks while preserving NULL sockets and unsupported socket types.

## Continuation rules

Preserve the dirty tree and existing artifacts. Keep C/H/PY/PATCH/configuration/registry files frozen while runs are active; policy tests also create temporary source files and must wait until frozen runs finish. Use fresh output directories. Inspect exact JSON schedules, exit codes, model warnings and selected-function CSV rows; do not count unrelated or Dead properties. Separate independent, caller, dependency, helper and native evidence.

The latest completed batches passed 31 proof-policy and 15 feature tests, native preprocessing/token comparisons and input-hash checks. Production executable C and installed models remain unchanged. The broader queue is `eva-first-investigation-queue.json`; `targets.json` stores per-target proof configuration. Many investigations remain open. No reason for the earlier chat's precaution stop has been established from these artifacts.
