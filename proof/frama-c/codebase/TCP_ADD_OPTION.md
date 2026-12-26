# TCP option insertion

The rejection scope closes **74/74 independent goals**, including all 28 runtime checks. The general candidate reaches **44/50**: option-object write validity, the frame and three memcpy prerequisites remain open. Production sources remain unchanged.

Lengths 254–255 return failure before reading either pointer, so the scoped contract permits NULL or otherwise unused inputs. Shorter rejecting lengths require only a readable, initialized header-offset field and insufficient capacity. All 16 four-bit offset values remain available; unused header fields, options and payload need no initialization. The contract proves failure, no writes, termination and no exceptional exit.

The actual insertion code remains present behind a checked exclusion. Typed reports incompatible casts in that unreachable suffix. The exclusion goal was inspected: it uses only scalar length/offset arithmetic, without copy/cast model terms. This does not certify the general memory model. Toolwide unsupported alignment/function-pointer checks remain documented.

The original-contract baseline closes61/74 with the full prover portfolio. A general contract with conditional reads and only actual payload-range separation reaches41/48. One padding progress invariant closes the exact final-header-length post, giving44/50 and26/28RTE. Payload aliases are allowed where memcpy ranges do not overlap; no claim that prefix/padding-alias inputs preserve their entry bytes is made.

Full rejection caller WP aborts on flexible-array translation. An identical target-only replay closes2/2 but retains one Unknown caller offset-preservation assertion. A second caller partitions all 16 offsets and their complete rejecting length ranges: it closes2/2 target goals, validates49 genuine assertions,51 call preconditions and the dependency clause. Its raw selected report is148Valid27Dead1deliberateFalse. Neither is a full caller WP proof.

**2,968,837 ASan/UBSan calls** pass:180,225 successful insertions,2,788,612 rejections and18,945 legal payload-alias cases. Tests cover every byte length/kind, legal four-bit offsets, packed offsets0/1/3, partial/readonly/NULL rejection inputs and complete containing-buffer frames. The byte oracle respects actual prefix/padding-before-copy ordering. The original implementation and libc memcpy are used without traps or omitted functions.

Six strict caller units, an arithmetic exclusion audit, a rejected false post, stable hashes and31policy/15feature tests pass. Earlier driver/export/initializer failures are retained. The candidate remains unregistered. [Evidence](tcp-add-option-results.json) includes raw attempts, tool versions, hashes and annotation counts; [candidate/replay patch](tcp-add-option-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_add_option.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_add_option.py --run proof/frama-c/codebase/out-net-mac-third --scope reject --out FRESH_REJECT
python3 proof/frama-c/codebase/verify_tcp_add_option_context.py --proof-run FRESH_REJECT --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_add_option_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
