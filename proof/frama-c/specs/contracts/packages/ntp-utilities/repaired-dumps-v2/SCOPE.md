# Repaired NTP dump candidate revision 2 (preparation only)

The only candidate change is the Packet header storage/initialization expression: a guarded 48-byte read-only extent replaces whole `NtpHeader` validity and initialization. The actual packed header is measured at 48 bytes and has a flexible array after that header. The earlier whole-struct expression triggered undefined-array-size warnings and a WP duplicate IsInit symbol failure, even in the short behavior selection.

This is a bounded model-expression comparison, not a proof of equivalence between pointer/type predicates. It preserves the `length < 48` branch without packet requirements and adds no constraints on poll, logger state, aliases, helper success, appended bytes or callbacks. All 48 header bytes are actually accessed by a full print; actual output/state preservation and appended-extension storage remain open. No memory-model change, provider replacement or implementation edit occurs. No success is inferred before fresh exports. Extension contract, all helper clauses, caller bodies, and source inputs remain unchanged. Revision1 remains historical with its exact scopes and model failure.

The scheduled refinement count is one for this primary pair; no further strengthening is planned to force closure. Public acceptance remains false.
