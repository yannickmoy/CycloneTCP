# DNS name encoding

[Evidence](dns-encode-results.json), [annotation patch](dns-encode-annotations.patch), [caller replay](verify_dns_encode_context.py).

`dnsEncodeName` passes **83/83 independent WP goals**, including 37 runtime-check goals. The caller replay closes **27/27 supplemental goals and all 158 selected properties**, with no Dead selected property. All three From locations validate. Eva proves 15 of 17 caller assertions directly; WP closes the two marker assertions.

The contract allows a NULL output pointer for length queries, requires a valid initialized input string, and requires a separate writable buffer of input length plus two for non-NULL output. It does not impose a label-length or total DNS-name limit on inputs. Oversized labels may be copied before being rejected. Source and output bounds must be representable; the contract does not promise a full wire-format theorem or an exact success predicate. It proves result zero or original input length plus two modulo size_t, initialized positive output, frame, and memory safety. Definition and header contracts agree.

Termination is conditional on original input length being at most UINT32_MAX. The uint_t label index can wrap on longer labels. A source-linked scalar control proves the wrap and failure of the natural remaining-distance decrease: six WP goals and five native scalar assertions pass. This does not execute the production function on a multi-gigabyte object or claim that all longer names fail to terminate.

The bounded caller covers empty and single-dot inputs, one and two labels, trailing and adjacent separators, 63/64-byte label boundaries, initially unwritten output, partial writes on rejection, repeated calls, and source/outer-marker preservation. Eva's 70-iteration unroll annotations improve precision without restricting the analyzed input domain. The independent proof does not depend on these bounded callers.

The native ASan/UBSan campaign passes **175,476 actual production calls**, compared with a delimiter-based oracle for result, complete output bytes, partial writes and source preservation. It includes all strings through length eight over four characters, all single-octet inputs, boundary labels and a five-label name. One separate in-place call reproduces an ASan heap-buffer-overflow: the initial string and output capacity are valid, but the call violates the separation requirement. This negative control is outside the accepted contract; no network reachability or production C fix is claimed.

The first attempt left two initialization invariants open and all From clauses Unknown. Explicit source-byte control dependencies close From. A checked assertion exposes unsigned increment wrap; preserving both the whole original source initialization and the current suffix initialization closes the remaining obligations. No axiom or C statement changed. Eleven invariants, one loop frame and variant, one checked assertion and one production Eva unroll annotation were added, alongside six requirements, two postconditions, three From statements and two behaviors in each primary/header contract copy.

Accepted logs contain no incompatible casts, union warnings or implicit memory-model hypotheses. The existing pinned local string model remains an assumption. Stable source hashes, native preprocessing equivalence, strict native caller checks, 30 policy tests and eleven feature tests pass. Prior unrelated proofs are not recertified by this checkpoint.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dns-encode-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dns_encode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dns_encode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dns_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dns_encode_wrap.py --run FRESH --out FRESH_WRAP
python3 proof/frama-c/codebase/verify_dns_encode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
