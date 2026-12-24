# Completion pass: independent WP and generated Eva contexts

This pass starts from all 6,250 inventory identities without a recorded
independent WP proof. This includes six earlier context-only successes and
functions whose build prerequisites still fail. The baseline is the cumulative
status export; historical successes are not a whole-program theorem.

The broad retry in `out-completion-restart-20261221/workspace/CycloneTCP`
**completed all 6,250 attempts on 2026-12-21 at 19:33 UTC**, with final integrity
checks passing. The earlier sweep stopped after 2,718 outcomes without a final
integrity check or startup manifest; those partial results remain diagnostic only.
The completed sweep enables reviewed callee interfaces and pinned SDK profiles,
and attempts Eva, independent WP, and a separate WP run loading the Eva state.

The [completed retry report](BROAD_RETRY_RESULTS.md) reviews the 10 raw WP
successes and 203 raw context successes. It adds 178 accepted context-only results,
bringing cumulative totals to **366 independent WP and 201 context-only**.
Most new contexts are empty callbacks or constant-return bodies. Completion means
that every selected outcome was recorded; many proofs remain unresolved.

## Completed refinements

Before the broad retry, the refinements brought cumulative totals to
**366 independent WP proofs and 23 additional context-only successes**, compared
with 363 and six before this pass. The three new independent proofs are `coapClientGetMaxBlockSize`,
`snmpGetHashAlgo` and `snmpGetMacLength`. The 17 additional context successes
comprise six more CoAP helpers/wrappers, the LLDP MIB interval getter, eight
MQTT-SN formatters and both IPv4/IPv6 hole-insertion helpers. See the
[accepted function index](../PROVED_FUNCTIONS.md) for all identities.

- [46-function retry](completion-round3-results.json): completed attempts of the
  earlier locally unproved cohort and selected refined dependencies. Several
  of its outcomes are superseded by the corrected dependency replay below.
- [12-function dependency replay](completion-refinements-results.json): all 12
  have context successes. Six close their modular WP goals; only two have their
  selected dependencies independently closed, including the already-counted
  LLDP helper. CoAP caller successes remain conditional independently.
- [Six MQTT-SN formatters](completion-mqtt-results.json): all six have context
  successes. Five independent runs still fail the byte-initialization cut after
  typed payload writes; the remaining modular success depends on the header
  formatter, whose proof is context-only.
- [Four checksum helpers](completion-checksum-results.json): the chunked helpers
  gain readable/initialized chunk requirements, a loop frame and variant, and
  two range assertions. Three modular caller proofs close, but remain conditional
  on `ipCalcChecksum`, whose alignment checks are unresolved. Constructed checksum
  contexts are retained as unsuccessful diagnostics, not accepted proofs.

- [Buffer membership and fragment frames](completion-membership-results.json):
  `netBufferAt` proves 47/47 obligations, including a new postcondition identifying
  the chunk containing its returned range. Both find-hole helpers propagate it;
  both insertion helpers use bounded hole-object frames and checked cut points.
  The four fragment contexts pass, including 53 properties per insertion helper.
  The existing `netBufferAt` independent proof supersedes its unsuccessful generic
  Eva context; that latter context is not counted as a success.
- [Two metadata selectors](completion-selectors-results.json): both prove 21/21
  obligations independently, with all six compile-time selection branches enabled.
  Their contracts state read-only effects and valid-pointer/bounded-length outputs.

The production changes in these completed refinements are annotations only.
Native preprocessing matches the approved executable baseline, and completed
batch records passed the frozen-input checks. The [incremental patch](completion-annotations.patch)
changes 18 production C/header files and passes reverse-application checking.
The [change census](completion-changes.json) records 53 added preconditions,
74 postconditions, 58 frames (including result dependencies), 19 assertions,
two loop invariants, one loop frame, one variant and one predicate. These are
lexical deltas, including header copies, not goal counts. Caller dependencies and the
scope of constructed contexts are kept explicit in each accepted record.

## Proof distinctions

- Fresh independent WP runs never load Eva states or Eva-only callee bodies.
- Combined runs load the saved Eva state and are limited to that entry context.
- A caller's modular success remains conditional until its callee contracts
  are verified or their assumptions are explicitly reported.
- Unknown and dead target properties do not count as proofs. Caller obligations
  in the generated wrapper are reported separately from the target body.
- Parsing, zero process exit, or a partial WP report is insufficient evidence.
- The local string model removes only `non_escaping` and its four uses; this
  model assumption remains part of every reported result.

## Refinements under investigation

The LLDP getter uses field initialization rather than whole-structure padding
initialization. The MIB caller additionally requires its output to be separated
from `lldpMibBase`, matching the memory-model hypothesis printed by WP.

CoAP parsing contracts describe field-level initialized outputs and explicit
output/return dependencies. Packet headers contain bit-fields: Frama-C 33
rejects the Bytes model for these functions. The rejected trial is retained as
a failed attempt, not accepted from its partial goal counters.

The constructed CoAP contexts allocate a local message with arbitrary initialized
packet bytes and a length between zero and `COAP_MAX_MSG_SIZE`, with distinct
local outputs. Client wrappers also exercise null arguments. These contexts
cover a bounded storage layout; parser contracts accepting larger buffers and
other aliasing/provenance layouts are not covered by this context certificate.
They do not assume target postconditions. Additional real callee bodies are
linked only into Eva; independent WP remains modular.

## Replay

Run commands from the CycloneTCP root. For example, regenerate the six formatter
attempts, including saved Eva states and combined WP runs:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/completion-mqtt-selection.json \
  --out proof/frama-c/codebase/out-completion-mqtt-replay \
  --context-after-proved --jobs 1 --wall-timeout 60 --timeout 3 \
  --eva-timeout 30 --context-wp-timeout 45

python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-completion-mqtt-replay/mqtt_sn__mqtt_sn_message.c/mqttSnFormatPubAck/eva/mqttSnFormatPubAck/combined/command.txt
```

This opens the saved Eva state and repeats WP with the recorded settings.
The neighboring `eva/FUNCTION/command.txt` reruns Eva; the outer
`FUNCTION/command.txt` runs independent WP. A timeout before Eva saves its state
cannot be replayed as a combined proof. The runner's nonzero exit indicates
incomplete independent proofs even when context proofs succeed.

For the original 12-function evidence, use its frozen checkout's GUI helper so
that displayed source lines match the serialized AST:

```sh
(
  cd proof/frama-c/codebase/out-completion-snapshot-v2/workspace/CycloneTCP
  python3 proof/frama-c/gui.py \
    proof/frama-c/codebase/out-refined-dependencies/coap__coap_message.c/coapGetPayload/eva/coapGetPayload/combined/command.txt
)
```

The corresponding current-tree replay selection is
`completion-refinements-selection.json`; use the runner command above with that
selection and a distinct output directory. Set `--wall-timeout 90` and
`--context-wp-timeout 45` for that cohort. Saved source-bound records do not
silently recertify later edits to shared headers.

### Broad retry and progress

The full replay command is:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/completion-all-selection.json \
  --out proof/frama-c/codebase/out-completion-all-replay \
  --jobs 3 --wall-timeout 30 --diagnostic-wall-timeout 10 --timeout 3 \
  --eva-timeout 5 --context-wp-timeout 10 \
  --contract-interfaces --context-after-proved \
  --sdk-root proof/frama-c/codebase/out-dependency-search/sdks \
  --sdk-manifest proof/frama-c/codebase/sdk-proof-profiles.json
```

It requires the previously prepared pinned SDK cache. Keep inputs unchanged
throughout a batch. For the completed frozen sweep, inspect its final outcome summary:

```sh
python3 proof/frama-c/codebase/completion_progress.py \
  --run proof/frama-c/codebase/out-completion-restart-20261221/workspace/CycloneTCP/proof/frama-c/codebase/out-completion-pass/run \
  --selection proof/frama-c/codebase/completion-all-selection.json
```

The helper labels incomplete runs as `partial_diagnostics_not_certificates`.
The background collector saved the integrity-checked runner summary in
`completion-broad-results.json`. The subsequent acceptance decisions and body
review are recorded in `completion-broad-review.json`; raw statuses alone are
not cumulative proof certificates. Progress
is saved under `out-completion-planning/broad-progress.json`.

The service is now inactive after successful completion. Inspect it or its saved
runner log from the project root:

```sh
systemctl --user status cyclonetcp-proof-broad.service
tail -n 30 proof/frama-c/codebase/out-completion-restart-20261221/workspace/CycloneTCP/proof/frama-c/codebase/out-completion-pass/run/controller/runner.log
```

If interrupted, restart it with `systemctl --user start cyclonetcp-proof-broad.service`.
The controller automatically adds `--resume` when a startup manifest exists.
Resume validates the exact selected functions, sources, external dependencies,
prover executables/versions, configuration and saved artifact hashes. It skips
completed attempts, including unresolved ones, and retries interrupted attempts.
It refuses changed inputs instead of combining incompatible runs. Use a new
output directory to rerun completed failures with different settings.

The controller copies the final summary automatically only after the runner's
end-of-run checks pass. Its service exit is successful even if the completed
summary contains unresolved functions. A failure without a new summary remains
an incomplete run. The controller's `exit.json` records that distinction.
Source and dependency files used by the frozen run must remain unchanged.

Checkpoint validation was tested with 50 codebase tests (one optional dependency
skip), 13 policy tests, and a real two-function fresh/resume replay. The restart
changes proof orchestration only; it adds no production C changes.

Raw `out*` directories are temporary artifacts and remain ignored by Git.
Versioned selections, scripts, contexts and completed result records are the
replay materials.

## Callee contract visibility

The audit found 335 existing definition contracts without declaration contracts.
Copying field-level contracts into cyclic public headers can fail because the
structure is incomplete where the prototype is parsed. The optional
`--contract-interfaces` runner setting generates declaration-only translation
units after complete types are available. It copies existing contracts,
signatures, feature conditions, and annotation guards, including the callee's
own trace-level condition. It does not import implementations or invent effects.

The checked selection contains 332 functions. `netGetDefaultContext` and
`netGetDefaultInterface` refer to private static state and are excluded;
`pcapDriverUpdateMacAddrFilter` needs a platform-specific interface. Generated
files, their hashes, imported source identities, and source hashes are recorded
with each profile. Their contents and the selection manifest are checked again
at the end. Contract visibility does not discharge callee verification.

## Dependency validation

The optional `-from-verify-assigns` check found that conditional writes need
self-dependencies. For example, a parser that leaves `*consumed` unchanged on an
error needs that previous value among its dependencies, even when the caller
is allowed to provide uninitialized output storage:

```c
assigns *consumed \from *consumed, length, p[0 .. length-1],
   indirect:p, indirect:length, indirect:p[0 .. length-1], indirect:consumed;
```

This does not justify adding an initialization precondition for an output.
A separate success postcondition describes when the output becomes initialized.
Direct and indirect dependencies can both be needed for one parameter. The
CoAP option parser also needs a conservative direct pointer dependency for the
consumed count computed by pointer subtraction. Its numeric postcondition
continues to constrain that count.

The fixed-size, arbitrary-byte dependency check validates both header-parser
clauses and all six option-parser clauses after these corrections. It is a
context check, not a dependency theorem for all permitted buffers and lengths.
The earlier variable-length/loop context produced unknown dependencies and is
retained as diagnostic evidence.

## Why the fragment frame needed more than validity

A returned range can be valid and initialized without its contract identifying
which allocation contains it. The caller needs that relationship to show that
its writes stay within the buffer chunks. `netBufferContainsRange` supplies the
relationship; it is proved for `netBufferAt`, not assumed as an axiom.

The first bounded frame used a comprehension of individual bytes. The printed
WP obligation required a two-byte field store to fit inside one byte element.
A comprehension whose elements were ranges was rejected as unsupported sets of
sets. The final comprehension uses whole `Ipv4HoleDesc`/`Ipv6HoleDesc` objects
at byte offsets where the complete object fits within a chunk. This describes
contiguous regions large enough for each store while remaining inside the
recorded chunk lengths. The resulting frame obligations pass in the constructed
contexts. Superseded trials and printed obligations remain diagnostic artifacts.

Replay the five-function cohort with `completion-membership-selection.json`,
`--context-after-proved --wall-timeout 90 --eva-timeout 30 --context-wp-timeout 90`.
The original evidence is under the isolated declaration-trial checkout's
`out-buffer-membership-objects` directory; use that checkout's GUI helper to
inspect its saved state, or regenerate the selection in the current checkout.

## SDK configurations

`--sdk-root` enables the pinned vendor recipes. SDK revisions and files,
generated configuration files, and the manifest are checked for changes.
`--sdk-manifest` selects a separately reviewed manifest when current annotations
or the proof configuration differ from the historical compilation experiment.
The current derived manifest retains vendor revisions and recipes, adds the
existing `SOCKET_MAX_MULTICAST_SOURCES=4` configuration choice, and updates hashes
for 55 annotation-only source changes checked against the approved executable
baseline. Native compilation and Frama-C parsing are repeated before proofs;
the old successful parse counts are not treated as fresh proof results.

## Confirmed runtime issue

Follow-up: the [full-width range repair](RAND_RANGE_REPAIR.md) has now been
applied and verified separately during the Eva-first campaign. The description
below records the original finding and its then-unapplied proposal.

`netGenerateRandRange(context, 0, UINT32_MAX)` computes a zero divisor because
`max - min + 1` wraps in unsigned 32-bit arithmetic. UBSan reports division by
zero in the unchanged production implementation. See
[the reproduction](repro_rand_range.c), [the recorded result](rand-range-finding.json),
and [the proposed patch](proposed-rand-range-fix.patch).
The patch is not applied to production. A temporary patched copy passes the same
full-range UBSan reproduction; this is a single-case check, not an exhaustive
proof of the fix. It handles the full range directly; the current production proof
must remain incomplete for that input. No precondition was added to hide it.
