# Parallel mDNS message allocation and deletion

This batch investigates `mdnsCreateMessage` and `mdnsDeleteMessage` with distinct annotation-only views. The NULL-buffer Delete scope closes 19/19 obligations (8/8 RTE) in the worker run, and its ordinary fixture closes 6/6. Create, general ownership, allocator helpers and ordinary callers remain open. The investigation remains `reviewed=false`, `accepted=false`, `certified=false`; no production implementation, model, provider or configuration changes are imported.

NULL Delete requires only readable initialized `message->buffer` equal to NULL. Other fields are neither read nor written. It permits sparse message storage but not a NULL message pointer. General Delete first invokes real buffer cleanup and frees the containing allocation, then writes the message buffer and length. Those output fields must survive every owned free; entry validity alone does not establish that ownership condition. Header, offset and shared count are left unchanged. Positive native checks do not dereference the stale header pointer after deletion.

Create's candidate requires five writable fields: buffer, offset, DNS header, shared count and length. It allows initially uninitialized values and imposes no requirements on unused fields. These writable-field requirements cover possible success and are stronger than the failure branch alone needs. The candidate explicitly uses `terminates false` and `exits true`, has no bounded whole-heap frame, and assumes no resource availability, freshness, freeability or ownership guarantee. Its nine ordinary postconditions remain candidates. Create overwrites an incoming buffer value without releasing it; that lifecycle observation does not justify requiring entry NULL.

The actual chain includes UDP/IP/Ethernet buffer allocation, netBufferAlloc, memPoolAlloc, no-RTOS osAllocMem and libc malloc. In the captured heap profile, Ethernet/VLAN/VMAN/tagging overhead, IPv6 overhead and UDP produce payload offset 82. The measured descriptor prefix is 152 bytes and first-chunk capacity 1,384 bytes; the 1,314-byte request fits. These are configuration/layout facts, not a portable allocation theorem. All helper declarations, definitions and loop annotations remain unchanged.

Allocation failure stores NULL in the message buffer and returns out-of-resources while preserving offset, header, length, shared count and unrelated fields. Success formats the fixed 12-byte DNS header; QR and AA reflect whether the response argument is nonzero, including negative values. It does not initialize the remaining payload or unrelated fields. The separate netBufferAt failure branch remains in formal/source analysis but has no native Create witness. No corrupted allocator metadata or substitute provider forces it.

Worker Create reports 30/94 (22/77 RTE), general targets 27/99, and the 362-goal actual-helper selection times out after 90 seconds without JSON. Selecting actual helper bodies retains modular contracts and does not establish an inlined closed chain. Allocation/free/length/access helpers retain their own gaps. Ordinary Delete target requirements are 0/6; Create target requirements are 5/5 within a 5/11 caller selection. Neither count establishes complete caller safety. The NULL-only Delete contract cannot replace a general caller API.

False Create selects ten posts, including nine ordinary posts. Only the deliberately false first post is its control and remains unproved; the six proved ordinary posts do not validate the false contract. Both actual-body false-post Eva controls are rejected. Qualified finite evidence yields two target frame clauses for NULL Delete and no target/helper From totals. Void `assigns nothing` does not acquire synthetic From obligations. Unknown, Invalid or unreachable, Dead and specification fallbacks remain explicit; allocator/free frames, netBufferAt pointer/range cuts and bitfield/initialization obligations are not assumed closed.

Three native views each pass plain and sanitized normal runs with 2,051 creates, 4,109 explicit deletes and three actual LinkChangeEvent callers. Response arguments cover -1,024 through 1,024 plus INT_MIN/INT_MAX. Tests check header bytes, layout, allocation metadata, preserved fields, repeated NULL deletion and multiple real allocation sizes. LinkChangeEvent uses actual state and clock bodies with NULL callback; arbitrary callbacks and general network behavior remain open.

All 39 strict syntax checks and 78 optimized builds pass across 13 translation units per view. Assertions remain enabled; 39 preprocessing comparisons include 13 reference self-comparisons. Seven genuine sanitizer abort controls per view cover NULL messages, invalid free ownership, stale freed buffers and message fields stored in allocations that Delete frees. Base-allocation and external-chunk aliases reach the actual final post-free writes; they are outside a domain requiring output fields to survive cleanup, not valid-domain failures.

A separate plain process caps its own address space at 32 MiB, retains actual successful messages until libc allocation fails, verifies preserved fields, then frees retained buffers. The worker observed 17,156 successes per view. Coordinator counts may differ and are recorded separately: this finite environment-dependent observation is not an allocator/resource theorem. No native test establishes initialization, effective-type legality, portability or all paths.

The original false-control clause-order parse failure and native fixture indentation-warning failure remain archived; corrected fresh runs retain production code and helper contracts. Coordinator checks include all ten source/header view identities, matched target C/H contracts, 24 captured source/header dependencies, exact commands and exported goal keys, Valid verdicts, all seven property fields, finite frame/From qualification and re-enumerated native headers. All 2,282 captured project C/H files are compared; four historical SNTP annotation differences have matching executable tokens and are unconsumed. The replay adapter only captures the actual coordinator baseline-selection path.

All 751 installed share files and eight resolved executable inputs are frozen. This does not capture every runtime library, plugin or compiler subprogram. Typed allocation/free, flexible arrays, packed bitfields, initialization and unsupported alignment/function-pointer checks remain qualified. Worker history verifies 25,476 prior hashes and 8,123 current frozen hashes; its 31 policy and 15 feature tests are distinct from main integration tests.


The fresh coordinator replay matches all exported goal outcomes, stage statuses and tracked warning counts. All 42 complete seven-field property reports contain 588 row pairs differing only in generated temporary directory labels for unrelated autoIpChangeState and ethUpdateErrorStats imported properties; every other field matches. Raw differences and a hash-bound classification audit are preserved. These Considered-valid imports are not selected positive proof or From evidence. Real allocation-failure counts also matched the worker at 17,156 per view, while remaining environment-specific.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-delete-null | 19/19 | 8/8 |
| formal/independent-create-fields | 30/94 | 22/77 |
| formal/helper-udpAllocBuffer | 4/7 | 2/5 |
| formal/helper-ipAllocBuffer | 6/9 | 4/7 |
| formal/helper-ethAllocBuffer | 8/10 | 6/8 |
| formal/helper-netBufferAlloc | 22/35 | 17/25 |
| formal/helper-netBufferSetLength | 110/127 | 62/73 |
| formal/helper-netBufferAt | 25/39 | 13/19 |
| formal/helper-netBufferFree | 9/11 | 0/0 |
| formal/helper-memPoolAlloc | 4/6 | 1/2 |
| formal/helper-memPoolFree | 3/4 | 0/0 |
| formal/helper-osAllocMem | 2/3 | 0/1 |
| formal/helper-osFreeMem | 2/3 | 0/0 |
| formal/false-null-posts | 0/1 | 0/0 |
| formal/false-create-posts | 6/10 | 0/0 |
| formal/fixture-delete-null | 6/6 | 0/0 |
| formal/fixture-create-query | 7/11 | 0/1 |
| formal/general-targets | 27/99 | 23/85 |
| formal/full-actual-helper-chain | No JSON; announced 362 | Unavailable |
| formal/affected-delete-requirements | 0/6 | 0/0 |
| formal/affected-create-requirements | 5/11 | 0/0 |

NULL-buffer Delete and five-writable-field Create scopes remain separate. Create has no termination, non-exit, bounded heap-frame or ownership guarantee. Missing reports supply no certificate; helper/caller gaps and native resource-count variance remain explicit.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}

Native allocation-failure count variance (environment-dependent): {}
