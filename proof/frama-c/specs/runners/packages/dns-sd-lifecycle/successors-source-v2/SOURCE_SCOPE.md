# Source-only successor preparation

No diagnostic, proof, native or provider execution belongs to this package. Recheck queue/handoffs and current source/catalog before each transition. Current target remains SendGoodbye until its bounded handoff. SendAnnouncement is sealed; no result transfer.

## Current SendGoodbye source boundary

Actual body caches service->context and context->interface before Create(TRUE), so pointer-value prefix readability/initialization is unconditional even on allocation failure. Then enumeration PTR, PTR, SRV and TXT run in that order with TTL zero; SRV/TXT set cache-flush. First error skips later fields/formatters/send, but Delete still executes after successful Create. Actual Send ignores UDP status and returns SetLength status. Keep no delivery claim. Ordinary callers RegisterService/UnregisterService and changes to instance/service lifecycle require a fresh exact caller audit, not a transfer from Tick or SendAnnouncement. Proposed initial interface is the same necessary prefix/result-set shape as Announcement, explicitly insufficient for general success-path safety. Native plan adapts the independent four-record oracle to TTL zero and preserves first-error partial answer counts and real allocation failures. Helper/status transfer is prohibited.

## DNS-SD Init/Deinit

Init logs before NULL parameter rejection. With non-NULL inputs, settings->interface is tested before settings->services and settings->numServices; preserve these short-circuits and unused storage. It caches the interface, clears context, then rereads settings for netContext/interface/services/count/announcements/ttl/callback. Overlapping context/settings therefore cannot be assumed preserved. It clears each service, writes the context backpointer and INIT state, rereading live context->numServices and context->services each iteration. Service/context/settings overlap can affect subsequent iterations; loop frames must be proved, not assumed from the visible write syntax. Lock then cached-interface attachment then live context->netContext reread for unlock complete the path. Do not equate memset bytes with pointer initialization in Typed.

Deinit(NULL) avoids all accesses. Non-NULL: lock reads context->netContext, then interface cached, interface->dnsSdResponderContext cleared, context->netContext reread for unlock, then context memset. No service entries are cleared or freed. Record field alias/reread effects and actual no-RTOS lock bodies; do not infer general thread/callback or lifetime closure. Candidate early NULL behaviors can be isolated, but the selected goal remains the general function with guarded initialization/writability. At most two justified refinements after initial frozen assessment.

Root owns shared source/catalog publication and acceptance. Reusable future sources stay in dedicated specs packages; raw outputs stay external. No new cryptographic or network-authenticity objective.
