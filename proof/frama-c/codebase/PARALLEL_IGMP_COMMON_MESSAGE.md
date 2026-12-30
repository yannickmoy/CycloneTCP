# IGMP common ProcessMessage and SendMessage investigation

Reviewed, accepted and certified remain false. Neither general API is proved. Initial and distinct minimal early-return candidates are separate theorems; no inventory, partition or combined numerator is claimed.

Receive computes unsigned GetLength-offset, returns when below8, otherwise requires contiguous At before ancillary.port, checksum, ttl and Host→Router→Snooping dispatch. Callback/attachment rereads after earlier dispatch remain open. Send has no minimum8 guard: it calls At, returns ERROR_FAILURE on NULL, otherwise performs source selection, sets unspecified source after selection error and still sends. Snooping dispatch or IPv4 send is followed by local Host/Router loopback even after send error.

The initial domain requires up to two descriptors, initialized metadata/payload, offset≤sum and guarded ttl!=1 ancillary for Receive. It is conservative where At would return before reading payload/ancillary. The single distinct core domain admits empty buffers with arbitrary offset, one short receive chunk, or two initialized lengths a,b with b>0 and offset<a for malformed spanning Send. Unused addresses, payload, maxChunkCount, ancillary and interface may remain unused. Empty0-offset wraps modulo2^64; some lengths return early, others reach At(count0)=NULL. Two uint16 lengths total≤131070, so the spanning case returns AtNULL without reading addresses or the second descriptor in At. GetLength still reads both lengths. Exact new C/H/private helper clauses have real body obligations and do not supply initialized values.

Initial Receive69/136 (RTE38/65), generic Length24/24, At43/59 and ChecksumEx143/188 remain separate. Core Receive69/139 (RTE38/65), Length27/27 and At37/44 remain separate. Send1770/core1773, checksum919 and core false Send97 timed out100s without JSON. Four flexible-array caller translations failed before scheduling. Missing schedules, Dead, Considered-valid, selected properties and conditional modular caller assertions are not closure.

Seven of13 intended requirement controls reject their intended clauses; six remain unresolved. All intended and additional rejected rows remain. Four initial/core false-post actual-body Eva rejections, false WP schedules and ordinary separation controls remain separate; partial valid false-contract subgoals do not establish consistency. Public receive fixture is finite actual ipv4DispatchDatagram with an empty buffer; no universal ordinary caller proof follows.

Each native original/core variant passes80empty offsets,36shorts,936spans,6375TTL rejects,25bad checksums,25unknown Host dispatch cases,92actual IPv4 source/address errors and3partial/readonly extras. Query lengths≥12 are excluded; Router/Snooping attachments are NULL and accepted handlers are abort-only. Send buffers include initialized lengths1/4/7 and constructed unspecified/broadcast source errors: they are not protocol-valid packets or evidence of network reachability. Actual header/router-alert/checksum, identification/statistics wrap, allocation/free and actual errors are observed without success providers or observer interposition.

The28 selected/linkable actual definitions are not universal execution coverage. Same-source functions remain grouped with verbatim per-variant definitions/prefixes and actual core/net_misc constants linked once. Thirty actual dependency units and27856 external headers are captured. Strict selected/caller builds and UBSan controls are finite captured GCC ABI evidence; whole-TU warning exceptions remain separate. Thirty-four direct/false aborts and two trace-profile rejections are preserved.

The1022-file seal,1107-file previous seal,50 seven-field CSVs, all751 share files and historical captured versions remain verified. The failed reader classified -ocode output as an input; the failed audit replaced repeated contract text at the wrong function. Both exact failures are archived; only read-only classification/named-span auditing changed, with no proof/native rerun. Main production code and installed models remain unchanged.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/igmpProcessMessage | 69/136 | 38/65 |
| primary/igmpSendMessage | No JSON; announced 1770 | Unavailable |
| primary/ipCalcChecksum | No JSON; announced 919 | Unavailable |
| primary/ipCalcChecksumEx | 143/188 | 70/77 |
| primary/netBufferAt | 43/59 | 15/21 |
| primary/netBufferGetLength | 24/24 | 9/9 |
| followup/igmpProcessMessage | 69/139 | 38/65 |
| followup/igmpSendMessage | No JSON; announced 1773 | Unavailable |
| followup/netBufferAt | 37/44 | 16/21 |
| followup/netBufferGetLength | 27/27 | 9/9 |
| evidence/core-proofEmptyWrap | No JSON; announced  | Unavailable |
| evidence/core-proofReadonly | 9/15 | 0/0 |
| evidence/core-proofReceiveEmpty | 9/9 | 0/0 |
| evidence/core-proofReceiveShort | 3/9 | 0/0 |
| evidence/core-proofSendEmpty | No JSON; announced  | Unavailable |
| evidence/core-proofSendSplit | 4/10 | 0/0 |
| evidence/false-core-igmpProcessMessage | 0/14 | 0/0 |
| evidence/false-core-igmpSendMessage | No JSON; announced 97 | Unavailable |
| evidence/false-igmpProcessMessage | 0/14 | 0/0 |
| evidence/false-igmpSendMessage | 16/97 | 0/0 |
| evidence/proofPublicReceive | 1/4 | 0/0 |
| evidence/proofReadonly | 10/23 | 0/0 |
| evidence/proofReceiveEmpty | No JSON; announced  | Unavailable |
| evidence/proofReceiveShort | 3/15 | 0/0 |
| evidence/proofReceiveTtl | 7/15 | 0/0 |
| evidence/proofSendEmpty | No JSON; announced  | Unavailable |
| evidence/proofSendSplit | 4/12 | 0/0 |
| evidence/proofSeparation | 1/2 | 0/0 |

Initial and core early-return scopes remain distinct. Neither target API nor the general helper/caller chain closes; missing schedules and conditional caller/helper obligations remain explicit. No partition or union is claimed.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {"primary/igmpSendMessage": {"coordinator": {"Cast with incompatible pointers types": 11, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 618, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 11, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 568, "valid_function not yet implemented": 0}}}
