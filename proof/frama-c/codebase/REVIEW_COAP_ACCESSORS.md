# CoAP client configuration review

Four candidates from the broad sweep now have fresh, reviewed independent WP
and generated-context Eva+WP results. This batch changes no production code,
contracts or proof target settings.

| Function | Independent WP | Combined WP | Valid combined body properties |
|---|---:|---:|---:|
| `coapClientSetTransportProtocol` | 17/17 | 14/14 | 12/12 |
| `coapClientSetTimeout` | 17/17 | 14/14 | 12/12 |
| `coapClientSetTokenLength` | 22/22 | 19/19 | 12/12 |
| `coapClientBindToInterface` | 17/17 | 14/14 | 12/12 |

Each wrapper call precondition is Valid. Eva proves the three runtime checks in
each body, so those checks do not need new WP goals in the combined report.
Independent WP proves them from source as part of the complete schedule.

## Scope and callee review

The compiled bodies retain their null checks and successful field writes.
The token setter also rejects lengths above the configured limit of eight.
The profile enables both the CoAP client and its DTLS fields. The functions only
set configuration fields; their only callees are mutex acquire and release.
Both actual `Common/os_port_none.c` bodies are empty and inlined. These proofs
establish safety under the existing validity contracts and the selected no-RTOS
configuration; they establish neither mutual exclusion nor safety of another
RTOS implementation.

Eva uses a same-signature library entry with pointer context depth/width one.
Both success and error returns remain reachable, and all 15 or 19 statements
are reached. Uninitialized padding in the generated context is not read. These
generated pointer graphs do not cover every storage or alias arrangement allowed
by the contracts; the separate independent WP results carry the contract scope.

Raw Eva emits three postcondition diagnostics per function saying that a behavior
may be inactive and no reduction was performed. Their exported statuses are
Unknown. These warnings do not indicate that a contradictory postcondition removed
a path: both returns and all statements remain reachable. All three postconditions
are proved independently by WP and are Valid in the combined report. Both raw
and combined reports are retained.

Global unsupported alignment/function-pointer checks remain visible. These targets
have no indirect calls or packed accesses; the reached typed field writes and
actual mutex bodies were reviewed. No dependency clause was added or certified
in this review, and no bodyless mutex specification was used as a fallback.

## Evidence and replay

[The result record](review-coap-accessors-results.json) preserves input/evidence
hashes, exact commands, compiled-profile information, individual scope reviews
and the original Eva Unknown properties. Native preprocessing remains byte-identical
to the approved executable baseline. Input-set, Common snapshot, profile and
checkpoint integrity checks pass. Both GUI forms were checked for every function.

The queue now contains 91 ordinary reviewed independent/context successes,
eleven conditional independent/context successes and seventeen additional
conditional context successes. There remain 5,968 pending investigations and
526 pending scope/callee reviews. These follow-ups overlap historical results;
they do not increase the old cumulative totals.
The subsequent [CoAP parser and enabled-feature review](REVIEW_COAP_REMAINING.md)
records later results and updated queue counts.

To inspect a saved combined attempt from the project root:

```sh
function=coapClientSetTokenLength
case_dir="proof/frama-c/codebase/out-review-coap-accessors/first/coap__coap_client.c/$function"
python3 proof/frama-c/gui.py "$case_dir/eva/$function/combined/command.txt"
```

Choose any function from the table. Use `"$case_dir/command.txt"` for independent
WP, or `"$case_dir/eva/$function/command.txt"` to rerun Eva from its generated entry.

For fresh runs, use `review-coap-accessors-selection.json` with
`verify_codebase.py --all-codebase --individual --eva-before-wp --eva-gate-wp
--contract-interfaces --context-after-proved --string-model local-no-non-escaping`
and a new output directory. The accepted batch uses two workers, two prover workers,
five-second prover timeouts, a 60-second independent wall limit, a 45-second Eva
limit and a 90-second combined limit. Raw evidence remains ignored under
`out-review-coap-accessors/first`.
