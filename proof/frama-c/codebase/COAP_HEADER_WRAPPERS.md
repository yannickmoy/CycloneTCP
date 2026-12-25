# CoAP header-setting wrappers

[Evidence](coap-header-wrappers-results.json), [annotation patch](coap-header-wrappers-annotations.patch).

All **100 independent modular wrapper goals pass**:33/33 for `coapClientSetType`,33/33 for `coapClientSetMethodCode`, and34/34 for `coapServerSetResponseCode`. All three registry flags remain false because their actual packed-header callees are still independently incomplete. These are proofs under the callee contracts, not complete call-chain certificates.

NULL inputs return ERROR_INVALID_PARAMETER without memory access. Non-NULL short messages return ERROR_INVALID_MESSAGE without touching header bytes, preserving read-only and initially unwritten cases. Long messages modify exactly the selected byte: code truncates modulo256; type changes bits4..5 modulo4 and preserves the other six bits. Full uint32 enum representations and every long size_t length are retained, including SIZE_MAX. No artificial maximum-message-length restriction is imposed. Code destinations need no old initialization; type requires only the byte whose other bits it preserves.

The initial short-message frame proof demanded that the destination byte be invalid even though the callee's short behavior forbids writes. The imported common frame was the union of behavior writes. Conditional common assigns clauses now expose the already-specified empty write range on short inputs, both in the actual setters and their wrappers. Complete/disjoint behavior guarantees and exact dependencies remain intact. This is an equivalent frame refinement, not a widened write permission.

The server additionally requires `object_pointer(&context->response)` for non-NULL calls: its body forms and passes that subobject pointer before calling the setter. This is an explicit new caller obligation, checked in the constructed callers including read-only short contexts. NULL calls impose no such requirement. Both client wrappers contain only a NULL comparison and pass-through call, so their lack of direct RTE goals has a reviewed exception; actual callee runtime checks and all call preconditions remain required. The server's generated pointer-value check is retained and proved.

Actual setter proofs remain **19/23 for coapSetType** and **23/25 for coapSetCode in each profile**. Type has one runtime-access gap and three bitfield/byte/frame gaps. Code retains the two checked packed-header address assertions; no open assertion is treated as an established fact. The new common frames have been included in those full retries.

Complete actual-body caller checks pass **12/12 with106 Valid properties** for the client code setter and **12/12 with116 Valid** for the server code setter, with the existing packed-memory-model qualification. The type caller has **12/13 goals,103 Valid and one Unknown**: the actual callee's exact containing-byte postcondition remains open, even though its caller assertions pass. Each caller has18 assertions. All **21 From instances** validate:12 wrapper clauses and nine callee clauses across the profiles. The type caller is not accepted as complete.

ASan/UBSan pass **2,568,231 actual calls**,856,077 per wrapper. Arithmetic byte oracles and full message/server-context byte frames cover all65,536 low enum parts under three high partitions and four long lengths; every first-byte/low-value pair; short lengths and fill/value patterns; read-only and unwritten short objects; minimally initialized success; and NULL inputs. Three negative controls prove real short-error/frame properties and reject false initialization of untouched header bytes.

Strict native caller typing, executable-token/preprocessing checks, frozen-input checks,31 policy tests and15 feature tests pass. No executable C, library model or axiom changed. Historical setter results retain their original source hashes; this investigation records the new conditional common frames separately.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-header-wrappers-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_header_wrappers_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_header_wrappers_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_header_wrappers_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_coap_header_wrappers_native.py --run FRESH --out FRESH_NATIVE
~~~

The main runner reports unreviewed targets; the type-context and actual-helper checks retain unresolved goals.
