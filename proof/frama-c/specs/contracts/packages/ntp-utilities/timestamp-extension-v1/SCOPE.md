# Timestamp and single-extension candidate interfaces

These are unreviewed original-body Importer candidates for the measured x86_64 little-endian, trace-enabled, no-RTOS profile. Both selected C/H interface copies are replaced only in a disposable private view. Every helper interface and body annotation remains unchanged.

Timestamp requirements concern the two actually read fields; no writable storage or separation is required. The first log call occurs before the second field read. Stdio/frame effects and input preservation therefore remain obligations, not entry assumptions.

Single-extension short lengths 0..3 require no pointer storage. Reached type reads need a four-byte object prefix but initialization only of fieldType; encoded length is unused. Non-structural values need exactly the reached value bytes. The structural logger's 4..7-byte early exit needs no extra header. At length>=8 only the two encoded length fields are initialized, and payload readability/initialization is guarded by the actual total-length acceptance test. Trailing unused bytes are not constrained. The 0x0404 type is endian-invariant; two explicit byte-swaps are measured-profile expressions, not a platform-independent theorem.

Termination and no-process-exit clauses are candidates under the actual helper and standard-library model assumptions. They are not certificates. Logging effects intentionally have no bounded global frame. Actual stdio, endian, name lookup, structural and array logger bodies are required; none is replaced by a successful provider. No cryptographic operation, strength, authenticity or delivery property is investigated.
