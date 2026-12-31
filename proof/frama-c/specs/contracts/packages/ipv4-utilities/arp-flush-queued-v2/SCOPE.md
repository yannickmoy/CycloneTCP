# ARP queued-packet flush candidate

This is an additive storage/normal-return candidate, not a complete owning-buffer API specification. The full queue path remains selected and its actual netBufferFree/SetLength/memPoolFree/osFreeMem contracts and bodies remain present. Descriptor initialization, ownership/freeability, later live queueSize and pointer rereads, overlap with freed allocations, and preservation of later queued buffers are separate unresolved obligations; no allocation-success or helper-return provider is introduced.

The unused interface argument has no requirement. State is read first. queueSize is only read for INCOMPLETE; other states need writable queueSize but no prior initialization, queue-item storage or buffer validity. Queue pointer-field readability/initialization and the measured table bound are conditional on that actual branch. No whole-entry/unused-field initialization or blanket separation is added.

The two resource-free behaviors receive precise frame/dependency and state-preservation candidates. The queued behavior retains the original broad effects. The normal-return queueSize postcondition does not establish safety, deallocation ownership, total termination or callback preservation. Original C/H terminates-false/exits-true, guarded effects and loop contracts remain unchanged; their incompleteness stays explicit.

The template must be concretized from the native/Frama measured profile and its intended additive declaration/definition merge compared against a reference annotation view before analysis. It is not directly importable. No previous allocator/free result is accepted through this candidate.

Revision2 changes only the two behavior From clauses: the destination address depends indirectly on entry, as computed for initial quietNone and emptyPending contexts. This changes/weakens the dependency guarantee, without changing entry domain, functional postconditions, original C/H clauses, helpers or bodies. This candidate is prepared but not executed until the complete initial capture closes; no result is inferred.
