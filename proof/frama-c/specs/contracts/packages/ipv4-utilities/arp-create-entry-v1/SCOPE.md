# ARP borrowed-slot creation candidate01

The function samples the real clock before any table read, returns and clears the first NONE slot, or prefers STALE eviction candidates and then strictly greater unsigned elapsed time. All PERMANENT returns NULL. It returns an existing cache slot, not heap allocation. Eviction calls real queued-packet cleanup, ChangeState(NONE), then memset.

This candidate adds interface readability and initialization only for reached state fields. It does not impose whole-table initialization or initialize unused timestamp/queue fields. The first-empty behavior additionally requires its actual destination slot writable; a readonly all-permanent table remains admitted. General timestamps, selected-destination writability, owned/freeable/nonduplicated buffers, queue bounds, callback/lifetime preservation and clock alias separation remain unresolved requirements rather than invented guarantees. Normal-return slot/state postconditions are distinct from safety, initialized pointer fields, termination or ownership.

All original C/H clauses and executable bodies remain. The public C/H candidate merge and ordinary caller cuts must be measured through the original-body importer. Library memset semantics remain an assumption; actual-byte native clearing does not certify Typed pointer initialization. Helper templates retain earlier incomplete interfaces as explicit hypotheses and receive fresh independent checks; no historical proof transfer.

The general schedule is attempted independently, alongside selected first-empty/permanent behavior and actual-body finite contexts. Invalid inputs are control observations, not proof of enforced native rejection. No whole-function success follows from selected frame/post success or zero RTE.
