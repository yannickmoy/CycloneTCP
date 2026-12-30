# Two successor candidates, source review only

ntpDumpExtension returns before any pointer read when length<4. With enough bytes it reads type, obtains the actual parameter name, performs strcmp and real stdio logging, then dispatches either structural byte-dump helper or generic byte array. The repaired `%zu` receives size_t. The encoded length member is unused by this direct helper; argument length controls its reads. Preserve this distinction and legitimate zero/sparse storage. Actual logging/array/endian bodies and existing library assumptions remain explicit. Structural AEAD dispatch is length/byte formatting only, no cryptographic operation or claim.

ntpDumpTimestamp has no length guard. It logs the actual endian seconds and fraction fields with scheduler wrappers. Initial readable/initialized fields do not by themselves prove their preservation across the first fprintf, especially with external stream alias effects; do not create an initialized-pointer or preservation bridge. Real no-RTOS bodies and libc hypotheses remain distinct from independent target proof. Do not expand old stream-buffer alias scenarios.

Both candidates remain contingent on the current two-primary batch's actual helper results and a fresh queue/handoff/cross-lane check before primary work. No baseline/analyzer/native program is started for these successors.
