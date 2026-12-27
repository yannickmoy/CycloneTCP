# TFTP DATA transitions

The **no-retransmission scope** passes81/81 independent goals, including21runtime checks, and85/85 with the actual byte-swap helper inlined, including23runtime checks. The actual helper separately passes2/2. The general function remains unreviewed because ACK packets from the correct port with the wrong block number invoke the socket layer.

The scope excludes exactly that retransmission case. A checked assertion proves the original call unreachable; removing the restriction makes that assertion fail. Accepted RRQ/ACK packets enterDATA, set `inDataLen` to length minus4 and reset `inDataPos`. RRQ acceptance also records the server port; ACK acceptance preserves it. Short packets, inactive states, RRQ block mismatches and wrong-port ACK packets preserve state.

Preconditions follow conditional reads and permit partial objects, uninitialized outputs, NULL short inputs and NULL packet pointers on ignored paths. All size_t lengths, uint16blocks/ports and uint32states remain available under the explicit scope. No separation is required. The proof uses the existing little-endian, debug-disabled profile; opcode and payload bytes are not read.

Target-only combined replays pass5/5 modular and4/4 with the helper inlined, with116/115Valid properties, oneDead exclusion assertion and one deliberate false assertion each. All54call preconditions, seven genuine caller assertions and seven target dependency clauses validate. The caller uses port123; the independent contract retains all ports. **Full-caller WP aborts on the flexible packet array**, including after fixing the caller port. These are not full-caller proofs.

**1,310,723 actual handler calls** and **65,536 standalone actual helper calls** pass ASan/UBSan. Checks cover byte order, states, size_t endpoints, read-only and partial objects, declared shared uint16block/TID layouts and complete initialized-object frames. The native harness replaces only `socketSendTo` with an explicit abort trap; it does not verify networking. Scoped cases never reach it. A separate excluded-case probe reaches it through the retained original retransmission function and aborts as expected.

Six strict callers, three rejected false postconditions, the removed-scope control and31policy/15feature tests pass. Production code, annotations and installed models remain unchanged.

[Evidence](tftp-data-results.json); [modular candidate](tftp-data-modular-proof.patch); [actual-helper candidate](tftp-data-inlined-proof.patch). Candidate patches include the required predicate/profile and helper views; replay with the maintained driver.

~~~sh
python3 proof/frama-c/codebase/verify_tftp_data.py --run proof/frama-c/codebase/out-tftp-data-baseline --implementation modular --context target-partitioned --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_tftp_data.py --run proof/frama-c/codebase/out-tftp-data-baseline --implementation inlined --context target-partitioned --out FRESH_ACTUAL
python3 proof/frama-c/codebase/verify_tftp_data_native.py --run proof/frama-c/codebase/out-tftp-data-baseline --out FRESH_NATIVE
~~~
