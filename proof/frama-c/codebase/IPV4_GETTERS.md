# IPv4 address, subnet-mask, gateway and DNS getters

[Evidence index](ipv4-getters-results.json), [annotation patch](ipv4-getters-annotations.patch), [context replay](verify_ipv4_getters_context.py), [dependency replay](verify_ipv4_getters_dependencies.py), [native context checks](verify_ipv4_getters_native_contexts.py).

`ipv4GetHostAddrEx` passes **80/80 independent WP goals**; `ipv4GetSubnetMaskEx`, `ipv4GetDefaultGatewayEx` and `ipv4GetDnsServer` each pass **48/48**, totaling **224/224**. All four are registered as proved. The actual no-RTOS lock chain passes **12/12 closure goals**; empty mutex bodies are dependency checks, not new meaningful function successes.

NULL interface/output arguments return ERROR_INVALID_PARAMETER without writes. A non-NULL unreadable/one-past counterpart is allowed in those early-error paths. An out-of-range index requires a writable output, writes zero and returns ERROR_OUT_OF_RANGE without reading the interface. In-range calls require readable interface storage, an initialized valid network-context pointer, and initialization only of the selected source field. The host getter reads the address only when the initialized state equals IPV4_ADDR_STATE_VALID; every other representable state returns zero and permits the address to remain unwritten.

The former whole-interface/output separation is reduced to separation between the output and the network-context pointer, on in-range paths only. This preserves that pointer for the unlock call. Exact source/output aliases and outputs into another compatible interface field are covered. The result uses the entry source value; outputs are initialized and only output storage changes. No other list entries need initialization.

The ordinary combined runs contain **125 Valid body properties**. Ordinary Eva leaves five of **150 caller requirements** Unknown (two host-address initialization requirements and three DNS initialization requirements). Complete same-process WP closes them, passing **77/77 supplemental goals**. All **60 caller controls** pass, including arbitrary values and indices, full unsigned 32-bit host states, early errors, unwritten storage, self-aliases, cross-field aliases and metadata preservation. The complete property table has **469 Valid properties** and two remaining original-context From clauses marked Unknown; those dependency clauses are checked separately below.

From validates **22 dependency clauses** across the original and supplemental contexts. The original host-state merge and DNS-index merge leave one clause each Unknown. Separate call sites for state ranges 0..1, state 2 and state 3..UINT32_MAX, and for each configured DNS slot, validate all **12 supplemental From clauses** and **138 supplemental caller requirements**. Arbitrary address values are retained. The original Unknown rows remain in the evidence. Supplemental Eva leaves one arbitrary stored-value postcondition per function Unknown; independent and original-context WP prove those postconditions.

The profile uses x86_64, the actual pinned no-RTOS backend, address-list capacity **1**, DNS capacity **2**, and an unsigned 32-bit address-state enum. Native static assertions verify the enum profile and supplemental contexts assert the reviewed capacities. Setter/getter contracts are not certificates for arbitrary RTOS backends or other profiles. Getter contracts remain on definitions because `ipv4.h` is parsed before the full `NetInterface` definition. The runner links actual definitions and exports interfaces after type completion.

The first alias harness mistakenly used the 64-bit MTU field as a 32-bit output. Those caller-context results are rejected, with diagnostics retained. The corrected harness uses the 32-bit interface-ID field. All four corrected original contexts and both supplemental contexts pass native type checks with incompatible-pointer conversions treated as errors; the only adapter replaces Frama-C builtin declarations with matching native prototypes. No production C changed. Native source preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass.

An unrelated `netStart` callback-type conversion warning and merged duplicate endian declarations remain outside the selected call chain; generic unsupported WP guards remain outside this checkpoint. The separate [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open. These getter proofs use Typed scalar reads and stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_getters_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_ipv4_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_getters_native_contexts.py --run FRESH --out FRESH_NATIVE --extra-entry FRESH_CONTEXT/from-cases/ipv4GetHostAddrEx/entry.c FRESH_CONTEXT/from-cases/ipv4GetDnsServer/entry.c
```

Exact original dependency and native commands, schedules, hashes and diagnostics are indexed above.
