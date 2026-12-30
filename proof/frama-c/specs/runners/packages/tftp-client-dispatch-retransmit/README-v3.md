# ProcessPacket / RetransmitPacket source-bound investigation

Run from the intended private CycloneTCP root. Reusable assets are under
`proof/frama-c/specs/{runners,contracts}/packages/tftp-client-dispatch-retransmit`;
outputs must be fresh directories outside specs. No production executable change
is part of this package. Candidate interfaces are not accepted providers.

1. Run `python3 -B <runners>/run_baseline.py --out <fresh-baseline>`.
   This is a fixed 15-second diagnostic profile generator, not a certificate and
   not retroactively covered by the later SDK/runtime capture.
2. Run `python3 -B <runners>/materialize.py --out <fresh-assets>`.
   It retains complete original C/H and exact selected body units, matching
   candidate C/H contracts and false-post controls. Source hashes are checked.
3. Run `python3 -B <runners>/run_phase_v4.py --run <baseline> --assets <assets>
   --out <fresh-setup> --phase setup`, then the recorded `audit_setup.py` reader.
   Native strict compile/preprocessing is required; a successful parse is not a
   proof. Actual body-token identities and consumed dependencies are checked.
4. Run the same phase entry point with `--phase import --out <fresh-import>`.
   It resolves the measured profile then strips matching function interfaces from
   an original-body view before ACSL Importer loading. Effective interface equality
   must pass. Inline statement annotations are not promoted to helper guarantees.
5. Run `--phase assess-eva --imports <import> --out <fresh-eva>`; inspect the
   closed reachable observations and From exports with the recorded readers.
6. Run `--phase assess-wp --imports <import> --eva <eva> --out <fresh-wp>`.
   The fixed callee-first schedule includes independent support checks, false and
   missing-requirement controls, modular callers, independent targets and saved
   finite contexts. Missing/failed/empty exports remain nonpositive.
7. Run `--phase native --out <fresh-native>`. Both views use actual source units,
   no-RTOS helpers and libc. Excluded UDP/TCP/raw/buffer backends abort. Only the
   candidate view runs negative controls; no successful backend is fabricated.
8. Finish with fresh `final-eva` then `final-wp` on the same final assets/import.
   A changed candidate needs fresh setup/import and affected callers. At most two
   substantive refinements are authorized; unclosed properties remain explicit.

Each separate phase uses the SDK wrapper and full-runtime v4 capture from its
start, with one analyzer/prover and unchanged 120-second wall/1-second prover
limits. Close all three captures before the next phase or any source/tool change.
The wrapper records real argv, native compiler/runtime dependencies, 751 installed
share files and the 32,376 SDK-header inventory, plus Frama/Opam/GCC/Python runtime
files. These identities do not establish the soundness of the models.

Contracts preserve short/error/readonly/sparse input paths where reached accesses
allow them. General dispatched and nonNULL-socket paths still have incomplete
callee/storage/alias domains. The first actual EventsRetry obstruction is missing
UDP-send effects followed by an unknown netUnlock precondition. Do not repair it
with an assumed frame or success provider. Both-zero IP addresses compare true;
an unsupported first length avoids reading a NULL second pointer.

The explicit canonical-template reconciliation was recorded after initial candidate
generation. Actual source C/H and previous lane contracts were read beforehand;
this is not claimed as a pre-generation catalog lookup. Lane-private revisions and
consumer lists require coordinator canonical publication and invalidation.

The sole refinement is replayed after closing/sealing initial phases: run
`prepare_quiet_revision_v1.py --contracts <initial-templates> --tools <runners>
--out <new-template-directory>`, then materialize with `--contracts <new-templates>`
into fresh assets. Use `run_phase_final.py` for fresh setup/import/final-eva/final-wp.
It rechecks all seven modular Packet callers as well as both independent targets,
all fourteen saved contexts, and controls. The original targets/helpers/interfaces
remain immutable. Six new quiet postconditions have zero changed requires;
new proof obligations remain distinct from unchanged-body native observations.

Final read-only validation uses explicit phase paths (no analyzer invocation):

```sh
python3 -B <runners>/validate_final_v2.py --assets <final-assets> --baseline <baseline> \
  --label assess-eva --phase <assess-eva> --sdk <assess-eva-sdk> --runtime <assess-eva-runtime> \
  --label assess-wp --phase <assess-wp> --sdk <assess-wp-sdk> --runtime <assess-wp-runtime> \
  --label initial-native --phase <initial-native> --sdk <initial-native-sdk> --runtime <initial-native-runtime> \
  --label final-eva --phase <final-eva> --sdk <final-eva-sdk> --runtime <final-eva-runtime> \
  --label final-wp --phase <final-wp> --sdk <final-wp-sdk> --runtime <final-wp-runtime> \
  --out <fresh-summary>
```

This validates successful nonempty schedules, exact goal keys, ordered source/argv,
full CSV continuations, source/model/runtime hashes, and the original native
controls. Solver verdict variance is allowed; failures and incomplete exports are
retained without being counted as successes. Historical archive/test checks are
separate and not required for this fresh replay summary. The six refined guarantees
are counted independently; the initial native execution only checks unchanged
executable behavior.

The revision audit's historical `unchanged_helpers` key includes Retransmit: it
contains 14 unchanged **other interfaces**, namely 13 support interfaces plus the
other selected target. It is not a 14-function helper proof set.
