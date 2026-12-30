# Repaired MLD Common Send/Process investigation

Local unreviewed worker submission; reviewed/accepted/certified=false. No production executable/model changes.

Early malformed-buffer/query-source/TTL/router-alert rejection domains only. Helper requirements, initialization and frame cuts prevent whole-API closure.

Candidate scope:
{
  "preparation_only": true,
  "baseline_capture_count": 34191,
  "baseline_manifest_sha256": "8859876f75b7904f08accbea122a0d1da4431f3b49927c92d532e1975bdc7f49",
  "baseline_status": {
    "exit": 1,
    "inputs_unchanged": true
  },
  "source_bound_domains": {
    "common_descriptor": "Readable initialized chunkCount<=2, valid reached ChunkDesc range and initialized length fields only; maxChunkCount/size always unused in target early paths. Zero count admits arbitrary size_t offset, preserving modulo underflow and actual At empty-loop return; original At no-overflow precondition can remain open. Nonzero count offset<=LengthSum. Two chunks admitted only end-offset or offset within first with positive second length (spanning failure); contiguous second-chunk cases excluded.",
    "Send": "Zero/end/spanning descriptors yield AtNULL before interface/destination reads. Onechunk offset<length admits initialized address, readable entire physical chunk plus typed24byte MldMessage storage at offset, only type initialized==QUERY. Logical remaining may be1..65535 while padded typed header remains24bytes, explicitly stronger backing scope. InterfaceNULL allowed; else readable containing interface with initialized nonpreferred addrList[0].state. Actual state helper returnsINVALID forNULL, exact fresh independently selected specification. No destination requirement; no write to caller objects, resultERROR_FAILURE versusNO_ADDRESS. No accepted checksum/backend theorem.",
    "Receive": "Zero/end/spanning or onechunk shortremaining<24 early returns with interface/pseudoHeader/ancillary/packet bytes unused. Onechunk remaining>=24 requires initialized address/readable physical chunk and typed24byte MldMessage storage, ancillary readable and ttl initialized. ttl!=1 excludes all message field reads; ttl==1 admits only initialized QUERY type and initialized routerAlert==FALSE. No interface/pseudoHeader requirements. Actual trace remainsdisabled fromprofile; no downstream Node provider.",
    "helpers": "Original GetLength/At contracts+loops retained and freshly selected. In particular metadata size/address init and logical no-overflow At requirements can be stronger than actual rejected target paths; keep resulting caller cuts. Fresh LinkLocal state return/frame/termination C contract plus complete-type private provider, bare original header noted. Actual checksum3 and swaps independently selected as general diagnostics, no imported success or byte-init bridge.",
    "ordinary": "Actual mldNodeSendListenerReport and icmpv6ProcessMessage bodies independently scheduled against scoped callees; successful report send and general receive outside theorem. No general public/network closure.",
    "native": "Actual original/candidate bodies, actual GetLength/At/LinkLocal/checksum/swaps and real global ancillary/IPv6 constants; sendDatagram and NodeProcess abort-only exclusions with direct controls. Finite early zero-count full-width offsets/partial descriptor fields/read-only/input alias cases; broad valid header send reaches abort after real checksum/formatting. Pseudoheader length mismatch observed only if actual prefix fixture confirms, no arbitrary successful backend or network/checksum-failure assertion. Formal malloc fixtures retain NULL branch and typed payload subobject layout; native declared typed24byte backing for short logical query bytes, not protocol-valid packets."
  },
  "planning": "No candidate generated or substantive run yet; exact formulas/argv/native oracles still to pin."
}

Exact separate schedules:
- primary/icmpv6ProcessMessage: 60/110, RTE 14/20
- primary/ipCalcChecksum: incomplete/missing export; announced [919]
- primary/ipCalcChecksumEx: 143/188, RTE 70/77
- primary/ipCalcUpperLayerChecksumEx: 21/24, RTE 3/3
- primary/ipv6GetLinkLocalAddrState: 8/8, RTE 4/4
- primary/mldNodeSendListenerReport: 13/47, RTE 9/22
- primary/mldProcessMessage: 27/51, RTE 7/16
- primary/mldSendMessage: 73/122, RTE 8/16
- primary/netBufferAt: 43/59, RTE 15/21
- primary/netBufferGetLength: 24/24, RTE 9/9
- primary/swapInt16: 2/2, RTE 0/0
- primary/swapInt32: 2/2, RTE 0/0
- evidence/combined-proofReceiveNoAlert: 3/7, RTE 0/0
- evidence/combined-proofSendQueryNull: 3/7, RTE 0/0
- evidence/false-ipv6GetLinkLocalAddrState: 0/2, RTE 0/0
- evidence/false-mldProcessMessage: 0/6, RTE 0/0
- evidence/false-mldSendMessage: 0/4, RTE 0/0
- evidence/false-separation-wp: 0/1, RTE 0/0
- evidence/modular-proofEmptyWrapped: 34/37, RTE 4/6
- evidence/modular-proofEmptyZero: 35/38, RTE 4/6
- evidence/modular-proofLinkLocalNull: 5/5, RTE 0/0
- evidence/modular-proofLinkLocalPartial: 5/5, RTE 0/0
- evidence/modular-proofOneEnd: 34/39, RTE 5/8
- evidence/modular-proofOneShort: 20/25, RTE 4/7
- evidence/modular-proofReceiveNoAlert: 20/29, RTE 6/11
- evidence/modular-proofReceiveTtlPartial: 21/29, RTE 6/11
- evidence/modular-proofSendQueryNull: 21/30, RTE 6/11
- evidence/modular-proofSendQueryReadonly: 19/29, RTE 6/11
- evidence/modular-proofSpan: 35/41, RTE 6/10

Controls: 9 effective Eva records; 4 named false WP rejection records; 19 ineffective records. Exact raw source/first-alarm/target-exit bindings retained.

Native per view1234restrictedprimary+256directhelpers,10expectedaborts.10actualdefinitions/6prefixes; no general API/network claim.

Limitations:
- Both primary contracts cover early rejection only. Buffer count0 permits arbitrary full-width size_t offsets, including modulo-wrapped GetLength-offset. At then returnsNULL in actual empty traversal; logical wrapped length is not physical backing. Count1/2 require reached descriptor lengths; two chunks admit only end or first-chunk-spanning offsets, excluding contiguous second-chunk packets. Original At metadata/payload/offset+length requirements remain stronger than some actual early cases and are open call obligations.
- Send admits one contiguous QUERY only with no PREFERRED link-local state: NULL interface is legitimate, otherwise readable containing interface and reached state initialized. Destination remains unused. Logical length can be1..65535 while candidate typed24-byte header/padded backing is stronger than actual type-byte read. Successful accepted checksum/send/Node paths are excluded. Remaining return/frame/termination/initialization and helper calls are not repaired by finite native success.
- Process admits logical short packets, NULL At results, TTL!=1, or TTL1 QUERY without routerAlert. Interface/pseudo-header stay unused. TTL!=1 does not require message fields initialized; short path does not require ancillary/payload. Candidate containing typed header is stronger than byte access. QueryV2, report, done and actual Node dispatch accepted paths remain outside domain.
- Fresh LinkLocalState helper retains original readable-state requirement and assigns-nothing frame; exact old-state return, termination and noexit are independently checked. Actual GetLength/At/checksum/endian helpers retain their original C/H contracts/loops; original At43/59 and checksum cuts are not successful assumed providers. No FRAMAC_BYTE_WORD_PROOFS, byte-to-word initialized bridge, returned-value bridge or Bytes result.
- Independent primary, original helpers, ordinary NodeSendListenerReport/ICMPv6ProcessMessage, modular finite caller, actual Eva and saved-context selections remain separate. Completed saved-target goals do not discharge producer Unknown/Invalid-or-unreachable entry/RTE/helper/From cuts. Exact producer and per-load state hashes retained. Missing JSON/timeout is not success or a complete inventory.
- The candidate Send result-only frame and Process assigns-nothing are obligations; they do not establish all real source writes absent until helper/branch conditions close. No extra precise Send From relation is claimed. Original helper From rows and finite entry effects are reported with exact statuses, separately from WP post/frame goals.
- Exactly3 private C contracts are proposed. Their private H declarations are bare because complete containing types are required; exact private provider declarations and merged definitions were parsed. Public headers remain original, and no completed public contract is installed. Other helper C/H/loop clauses remain literal original bytes.
- Native per view1234 restricted primary calls: empty20,end66,span704,query96,receive348;256 direct actual buffer/state/checksum/endian calls. Logical short Query1/4/7/23 uses typed24-byte padded backing, not a protocol-valid packet claim. Partial fields are checked as scalars; whole finite byte frames only where bytes were initialized. Some original At/model requirements are stronger than native partial metadata and these observations do not prove their satisfaction.
- Native10aborts/view:2 direct excluded services,3 reached actual Send prefixes,1 reached Process→Node prefix,3 actual-return false posts and1self-separation. Exclusions abort and never supply successful backend behavior. Reached Send executes actual checksum before inspecting live pseudoheader then aborts. No completed send, network observation or public caller theorem. Child-exit allocations in abort paths are not manually freed.
- Native10 selected definitions/six preserved source prefixes count linkage, not universal execution. Actual IPv6 constants and NET_DEFAULT ancillary globals appear once; core/net_misc prefix has zero selected functions. ASan+UBSan/GCC captured ABI, raw and leading-indentation PP identities and token identity retained. Bytewise checksum oracle is functional arithmetic only; actual fast wide reads retain effective-type/model qualifications.
- Actual native Send prefixes observe pseudoHeader.length bytes00 18 00 00 for length24, versus32-bit network representation00 00 00 18. Source uses htons into uint32. This is a local field-format defect candidate with actual-body boundary witness, not a demonstrated checksum/wire failure: ones-complement sums may be invariant to16-bit word relocation for ordinary lengths, and IPv6SendDatagram derives length from the buffer. No production fix applied; dedicated worker finding records this qualification.
- Source-bound negative efficacy requires intended first alarm and exact source row; false posts/self-separation additionally require own non-bottom return. Earlier alarms, Unknown or pruning remain ineffective. Native return witnesses do not repair formal control failures, and stricter precondition rejection need not be an actual C defect.
- Full751 installed shares, nativeSDK, resolvedtools/config/source/siblings are contemporaneously captured, not complete OS/shared-library image. Seven literal CSV columns, continuations and multiplicity retained. Narrow generated builtin-directory normalization preserves other fields; genuine solver/status/missing-export variance remains separate. No increased limits, executable/provider/model change or substantive refinement.

Candidate1 has exactly3 new C contracts, private bare headers and exact complete-type providers; no loop/body/model change.66zero-goal source/profile/parse/declaration diagnostics and18merged boundaries verified. Candidate2 copies every candidate1 byte and adds finite caller/control/native fixtures only.Fixture setup1 passed25 parses and5 strict/dependency stages then rejected native strict with two misleading-indentation warnings. Candidate3 changes exactly two native-fixture line breaks, tokens unchanged;7fresh rejected/pending strict/dependency stages pass. No completed parser, target/helper or primary rerun.

Policy31+feature15 tests passed under contemporaneous capture.
candidate1/replay.py --run fresh-baseline/run --out fresh-primary; candidate3/evidence.py and native_replay.py for finite evidence. Wrap every phase with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Read-only replay_validator.py takes explicit --run/--primary/--evidence/--native/--out and optional --expect. Strict goal/property identities/current argv/native reconstruction enforced, genuine solver/status/missing-report variance preserved.
