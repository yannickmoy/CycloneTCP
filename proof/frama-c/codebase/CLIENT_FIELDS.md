# HTTP and FTP client fields

[Evidence](client-fields-results.json), [annotation patch](client-fields-annotations.patch), [caller replay](verify_client_fields_context.py), [dependency replay](verify_client_fields_dependencies.py), [native type checks](verify_client_fields_native_contexts.py).

Seven functions are registered as proved, totaling **99/99 independent WP goals**:

| Function | Goals | Exact behavior |
| --- | ---: | --- |
| `httpClientRegisterTlsInitCallback` | 18/18 | Stores callback and opaque parameter, including NULL |
| `httpClientSetVersion` | 20/20 | Accepts HTTP 1.0/1.1; rejects other values without writes |
| `httpClientSetTimeout` | 13/13 | Stores any unsigned 32-bit timeout |
| `httpClientGetStatus` | 11/11 | Returns stored unsigned status, or zero for NULL context |
| `ftpClientRegisterTlsInitCallback` | 13/13 | Stores a non-NULL callback; rejects NULL callback |
| `ftpClientSetTimeout` | 13/13 | Stores any unsigned 32-bit timeout |
| `ftpClientGetReplyCode` | 11/11 | Returns stored unsigned reply code, or zero for NULL context |

All setters reject NULL context with ERROR_INVALID_PARAMETER. The HTTP version setter checks NULL context first, then returns ERROR_INVALID_VERSION for unsupported versions. An unsupported version can therefore be rejected with a one-past context pointer. The FTP callback setter similarly allows a one-past context when its callback is NULL. Successful stores require valid context storage but do not require old target fields initialized. Status getters require only readable context and the selected status field initialized; they do not enforce a three-digit range.

The HTTP callback parameter may be NULL, point to unwritten live storage, be one-past storage, or point into its own context. No pointee validity, initialization or separation is required because the pointer is stored without dereferencing it. Callback controls use two compatible declarations with exact native signatures; the selected functions never invoke them. This checkpoint certifies registration storage, not TLS handshakes or arbitrary callback effects.

The combined runs have **79 Valid body properties and 55 Valid caller requirements**. Complete same-process caller replay passes **47/47 supplemental goals and all 274 selected properties**. All **21 From clauses** validate. All **78 controls** pass, with 64 proved directly by Eva and fourteen remaining equalities closed by WP. They include zero/maximum timeouts, full-width and out-of-protocol-range status values, timestamp preservation, and buffer/network-pointer storage left unwritten. All seven native caller type checks pass.

The initial HTTP-version caller merged accepted and rejected inputs, leaving an initialization/frame assertion and one dependency unresolved despite the independent function proof. The final caller separates `[0,255]`, `[256,257]` and `[258,UINT32_MAX]`, retaining the entire unsigned domain. The two middle values are checked against the actual version constants by static assertions. This removes the state-merge ambiguity without restricting the function contract. Earlier diagnostics are preserved.

Declaration and definition contracts match. TLS support is enabled in the recorded HTTP/FTP profiles; disabling it removes the two registration bodies, which is not an additional proved fallback. There are no callees, new axioms or installed-model changes. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No executable C changed. These are source-bound results for the recorded x86_64 feature profiles; unselected callers and profiles are not certified.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/client-fields-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_client_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_client_fields_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_client_fields_native_contexts.py --run FRESH --out FRESH_NATIVE
```
