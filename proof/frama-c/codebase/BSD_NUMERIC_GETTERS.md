# BSD numeric option getters

[Evidence](bsd-numeric-getters-results.json), [annotation patch](bsd-numeric-getters-annotations.patch).

**All six getters pass 204 independent goals**, including 38 runtime/initialization checks. Their actual errno helper passes four independent goals. All 26 target From clauses pass, as does the helper's clause in each caller profile.

| Functions | Independent goals each | Caller goals / selected properties each | Length behavior on success |
| --- | ---: | ---: | --- |
| socketGetSoKeepAliveOption, socketGetTcpKeepIdleOption, socketGetTcpKeepIntvlOption, socketGetTcpKeepCntOption | 33/33 | 15/15 / 69 Valid | Preserve supplied length |
| socketGetSoSndBufOption, socketGetSoRcvBufOption | 36/36 | 14/14 / 71 Valid | Set length to sizeof(int_t) |

The contracts retain the original valid objects, initialized input fields and separation requirements. Option lengths cover the full signed-int32 domain. Data fields cover their complete signed-int32, uint32 or size_t domains. Short lengths return SOCKET_ERROR and store EFAULT. The keep-alive flag is copied as the selected profile's signed-int bool_t value, including noncanonical values; timing fields are divided by 1000. Probe counts and 64-bit buffer sizes retain the actual conversion to signed int32, including high-bit/large values. No artificial field<=INT_MAX precondition was added. These conversion claims are bound to the recorded x86_64 model and native compiler.

The first candidate mistakenly assumed the four keep-alive getters set optlen to sizeof(int_t). Each failed that postcondition at32/33 goals; each also had an Unknown optlen dependency. A native check with supplied length5 failed its incorrect expectation of4. Inspection confirms these four original bodies never write optlen. The final contracts state exact preservation and remove that unused write/From location. The callers and native reference were corrected, preserving every input length. This was a rejected specification/test assumption, not a production-code repair. Initial evidence and source snapshots are retained.

The final callers pass **88 supplemental goals and all418 selected properties**. All fourteen assertions per caller pass combined, ten directly in Eva. A checked assertion retains initialization of interval-generated arbitrary values; `-wp-no-filter-init` preserves the guarded postconditions. These constructed-storage caller results are separate from the independent contract proofs.

ASan/UBSan execute **2322444 calls total** against actual getter/helper bodies:344066 for the keep-alive flag,258050 for each uint32 count/timing getter, and602114 for each size_t buffer-size getter. Coverage uses4096 low seeds with four signed-int32, three uint32 or seven size_t partitions, including signed-32 conversion boundaries, values above2^32 and SIZE_MAX; all256 object byte patterns, three output positions, seven signed lengths, full frames and two minimally initialized calls per getter. Expected narrowing values use low32 extraction and a signed mathematical projection. Finite tests do not exhaust the field domains.

TCP and TCP keep-alive are enabled. The proof-local errno header checks an empty BSD_SOCKET_SET_ERRNO expansion; the actual helper's signed-conversion and initialization posts are reverified. Ten custom-hook native calls check actual hook effects for NULL/non-NULL handles and boundary unsigned codes, and the proof header rejects that nonempty hook. Custom hooks and disabled fallback profiles remain outside the theorem.

The fresh registered replay passes six strict native caller checks, production token/preprocessing equality, frozen input checks,31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-numeric-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_numeric_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_numeric_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_numeric_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_numeric_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_numeric_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
