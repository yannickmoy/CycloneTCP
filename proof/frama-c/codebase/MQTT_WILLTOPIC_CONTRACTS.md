# mqttSnFormatWillTopic: input requirements and Typed replay

The final Frama-C 33.0 replay proves **18/18 independent WP goals** (14 Qed,
four Alt-Ergo), and **20/20 target properties** in the combined Eva+WP report.
The combined WP phase has three goals, all proved by Qed. All six preconditions
at the constructed harness call are Valid. See [the recorded results](mqtt-willtopic-results.json).

These are successful goal results, not an unconditional memory-model certificate.
The runner retains `unproved` because the Typed union warning and missing-assigns
diagnostic require review. No selected goal remains unproved. No broad proof count
has been promoted by this retry.

## Applied contract

The declaration and definition now require:

- writable `message` storage;
- a valid, initialized, NUL-terminated `topicName`;
- initialized `flags` when the topic is nonempty;
- `strlen(topicName) <= MQTT_SN_MAX_MSG_SIZE - sizeof(MqttSnWillTopic) - sizeof(MqttSnExtHeader)`;
- separation of a nonempty source string from `message`.

The bound propagates `mqttSnFormatHeader`'s payload capacity requirement. In the
documented profile the limit is 1019 topic bytes: one flags byte and a four-byte
extended header fit in 1024 message bytes. The message's backing array has 1025
bytes, reserving the last slot for the helper's terminating NUL. Empty topics
remain valid, including aliases into message storage; no flags are consumed on
that branch. No executable production C was changed. The previous conservative
termination/exit clauses and absence of an explicit frame were left unchanged.

The production caller `mqttSnClientSendWillTopic` now owes these requirements at
its call. This retry does not establish that caller's complete proof or recursively
propagate its obligations to application entry points.

## Eva context and remaining review

The [explicit harness](contexts/mqtt_willtopic.c) supplies separate local message
and topic arrays, all flag values, and arbitrary initialized topic bytes with a
final NUL. It covers every length 0..1019 in this configuration, including empty
topics and both header formats. Output storage starts uninitialized. Other heap
layouts and the legal empty-topic alias case are outside this context.

Raw Eva proves 17/18 target checks. Its remaining check is the payload-initialization
precondition of `mqttSnFormatHeader`; the final combined WP run discharges it.
Eva reaches all 34 statements in the analyzed three-function call chain. It loses
the variable-length initialized-prefix correlation through the `strcpy` model;
its report also leaves the header helper's initialized-output postcondition Unknown.
That callee postcondition is not recertified by the target's green property table.
The target has no output postcondition relying on it in this retry.

The initial same-signature automatic wrapper proved only 15/18 target checks after
the first requirements were added, because its shallow synthesized string object
could not establish the string-library requirements. The explicit context fixed
those checks. Adding the guarded initialization requirement for the by-value flags
then closed all selected WP goals; before it, the full-range context retained one
initialization goal. Those intermediate attempts remain in separate directories.

Typed still warns at the union-containing assignment and the byte-buffer-to-packet
cast. Eva validates the reached pointer-alignment and memory-access checks, but this
does not validate arbitrary Typed representation reasoning. The skipped generic
`valid_function` warning has no corresponding indirect call in this function.
The local string model remains `local-no-non-escaping`; libc specifications are
trusted. The portfolio is configured for Qed, Alt-Ergo, Z3 and CVC5; only Qed and
Alt-Ergo were needed in the final independent report.

Native compilation, Frama-C parsing and production-token equivalence passed.
The 26 existing proof-policy tests passed. GUI commands were prepared with
`gui.py --print`; no GUI was opened by the agent.

## Replay

From the CycloneTCP root, using a fresh output directory:

```sh
PATH=/home/moy/framac_by_llm_project/.proof-tools/bin:/home/moy/.opam/default/bin:$PATH \
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual \
  --selection-file proof/frama-c/codebase/mqtt-willtopic-selection.json \
  --target-overrides proof/frama-c/codebase/mqtt-willtopic-targets.json \
  --out proof/frama-c/codebase/out-mqtt-willtopic-replay \
  --jobs 1 --prover-jobs 2 --timeout 5 --wall-timeout 60 \
  --eva-timeout 60 --context-wp-timeout 60 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Open the final saved Eva+WP context:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-mqtt-willtopic-contracts/final-initialized-flags/mqtt_sn__mqtt_sn_message.c/mqttSnFormatWillTopic/eva/mqttSnFormatWillTopic/combined/command.txt
```

Use the outer function directory's `command.txt` for independent WP, or
`eva/mqttSnFormatWillTopic/command.txt` to regenerate Eva. The GUI helper writes
fresh outputs, preserving the historical evidence. The [incremental patch](mqtt-willtopic-contracts.patch)
contains this task's contracts and replay materials, against the saved pre-task
working-tree state; it is not a standalone diff against pristine upstream.

The [online workaround search](UNION_BITFIELD_ONLINE_NOTES.md) is documented separately.
