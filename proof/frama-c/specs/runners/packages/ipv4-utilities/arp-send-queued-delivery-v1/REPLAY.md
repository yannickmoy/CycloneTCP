# Fresh replay and historical publication

Use a new external evidence root `E`, a source-bound snapshot at `R=E/snapshot01/project/CycloneTCP`, runner package root `S=.../specs/runners/packages/ipv4-utilities`, and contract package root `C=.../specs/contracts/packages/ipv4-utilities`. Set `W=.../specs/runners/packages/ntp-utilities/runtime-v5/capture.py`. These are caller-supplied paths. Do not copy old solver statuses or update old hashes.

The investigator activation maps manage the lane ledger; they are not required for a review replay. In particular a replay must not claim or modify the investigator's current lane. To avoid any dependency on historical activation metadata, the first two executable driver invocations can be run directly under the same runtime wrapper:

```sh
python3 -B "$W" --root "$R" --out "$E/baseline-full01" --input-root "$S/arp-send-queued-baseline-v1" -- python3 -B "$S/arp-send-queued-baseline-v1/baseline.py" --root "$R" --target arpSendQueuedPackets --out "$E/baseline01"
python3 -B "$W" --root "$R" --out "$E/preparation-full01" --input-root "$S/arp-send-queued-preparation-v1" --input-root "$C/arp-send-queued-v1" --input-root "$E/baseline01" --why3-config "$E/baseline01/run/why3.conf" -- python3 -B "$S/arp-send-queued-preparation-v1/prepare.py" --root "$R" --baseline "$E/baseline01/run" --template "$C/arp-send-queued-v1/send.acsl.in" --runtime-before "$E/preparation-full01/inputs-before.json" --out "$E/prepared01"
```

Run sequentially and inspect each completed status and stable before/after capture. Baseline timeout properties are diagnostic, not setup success or proof. Preserve generated config and frontend recipes; changing the measured profile requires separate qualification. The wrapper captures its own runtime closure and the source snapshot; explicit `--input-root` paths bind the extra driver/template inputs.

Then use `arp-send-queued-consumption-v1/map.py --evidence E --out E/CONSUMPTION_MAP01.json` and the checked mapped executor. It has no lane-activation dependency. Use formal-v4 readiness and formal maps as described in the preserved `arp-send-queued-replay-v1/REPLAY.md`, which generate fresh readiness01 and formal01 with no need to execute failed historical readiness01–03. Supply explicit `--readiness E/formal-readiness01` if tags differ. Only one analyzer/prover job may run in this lane.

Fresh native preparation/execution uses `arp-send-queued-replay-v1/fresh_native_map.py`: all180 preparation commands and228 execution commands, independent of the historical failed fixture preparation. Its captured plan check verifies output-path-normalized schedules only; it is not a second native execution.

Use the explicit-path read-only readers on fresh closed phases:

```sh
python3 -B "$S/arp-send-queued-native-audit-v2/native_audit.py" --map "$E/NATIVE_FRESH.json" --native "$E/native-fresh" --capture "$E/native-full-fresh" --out "$E/native-audit-fresh"
python3 -B "$S/arp-send-queued-audit-v3/validate.py" --formal "$E/formal01" --map "$E/FORMAL_MAP01.json" --freeze "$E/formal-full01" --out "$E/validation-fresh"
```

Capture those reader invocations too, with their own source packages, all explicit inputs and phase captures. The validators permit solver-result variation while enforcing exact schedules, four-part goal keys, successful nonempty exports, source hashes and literal seven-field TSV. Failed/empty/partial outputs remain diagnostic. The measured two quantified NIC continuations are source-bound; other printer forms fail closed. Exit recognition is deliberately limited to an explicit standalone zero count of the fixture entry in the target's own final-state block; grouped fields remain unrecognized rather than inferred. Original v1/v2 readers and completed56-control predecessor are retained; final v3 has61 captured controls.

`report-v1` and `publication-v1` are the original investigation's fixed-directory aggregation/seal tools; they bind its readiness04, native02, reader-controls02 and preserved failures. They are not a claim that arbitrary relocated phase names can be silently substituted. For a fresh replay, retain the explicit reader outputs and generate a separately source-bound review summary. Historical counts and acceptance never transfer. All reusable sources remain in specs; all logs, manifests and generated materializations remain external.
