# MQTT PUBLISH formatting

The general formatter remains **unreviewed**. The first-topic-overflow scope closes **200/200 independent obligations**, including **104/104 runtime checks**, and **4/4 caller obligations** in both the default 1024-byte profile and a one-byte buffer profile. A separate replay using the pinned installed `strlen` C model body closes **216/216**. This does not certify the native libc implementation or general successful formatting.

The contract has six requirements: a readable initialized topic pointer field, an object pointer for `context->buffer[0]`, a valid initialized string, a nonwrapping `strlen + 7`, and that extent exceeding the buffer. It guarantees `ERROR_BUFFER_OVERFLOW` with no writes. Read-only contexts and parameter objects are allowed; unused fields need no initialization. The checked local serializer-error assertion is proved independently. Default callers validate 36 preconditions and 18 assertions; small-buffer callers validate 96 and 48. The constant-return dependency remains Unknown.

Earlier wall timeouts and two model-extraction parse errors are preserved. The final model retains the installed `strlen` executable body and companion logic header, removes only its declaration contract in the isolated view, and adds two proved loop invariants and a checked variant. Its result remains relative to the existing string axioms.

## Confirmed length-check wrap

In the separately sent payload path, `mqttClientFormatPublish` computes `context->packetLen + publishInfo->payloadLen` in `size_t` before passing the result to `mqttSerializeHeader`. The header helper rejects remaining lengths at or above 268435456. A wrapped sum can instead be small and accepted.

For the pinned 64-bit profile, use topic `"A"`, QoS 0, `payloadLen = SIZE_MAX`, `fragLen = 1`, and a payload pointer valid for that one fragment. The three-byte variable header plus the declared payload length wraps to 2. The formatter returns `NO_ERROR` and produces the five header/topic bytes `30 02 00 01 41`. Thus the advertised remaining length is smaller than the variable header already present. The public `mqttClientPublishEx` null-parameter checks do not reject these values before calling the formatter; transport execution has not been exercised by this diagnostic.

The original formatter and serializer bodies pass **216 concrete Eva assertions over 72 cases**, also checked natively with ASan/UBSan. These include 36 wrap cases, accepted maximum-length boundaries and rejected nonwrapped boundaries, three topic lengths, three QoS values and two initial identifiers. Target/helper contracts and header loop annotations were removed in the isolated Eva view; no formatter postcondition was assumed. See `out-mqtt-publish-format-next/wrap-first/entry.c`, `properties.json`, `result.json`, and the input manifests.

A possible production correction is to check the payload length against the remaining-length limit **before addition**. No production correction has been applied. This is a formatter arithmetic/encoding finding; the diagnostic does not establish a transport memory error or an external attack path.

## Native coverage

**5,119,776 broader native calls** pass an oracle for the actual C behavior: 3,932,160 identifier/QoS/topic cases, 787,200 length cases, 7,200 separately sent payload cases and 393,216 flag combinations. The oracle deliberately retains unsigned wrapping; passing these checks does not make the wrapped encoding correct.

Separate early-topic-overflow runs cover buffer sizes 1, 6 and 1024, fully initialized frames, partially initialized unused fields, read-only contexts and topics through length 65536. The formatter reads the topic length before the first overflow decision; unlike the small-buffer subscription formatters, it cannot accept a null topic on this path.

Four strict caller compilations, false-postcondition controls for both models, a positive/negative overflow-guard pair, and a rejected zero loop variant pass. Parsed-body, token and input-hash audits pass; policy31/features15 pass. Native early-error calls total **1,325,586** across the three profiles; the groups overlap.

Production C/H, target registry and installed library models remain unchanged. [Evidence, failed attempts, schedules and hashes](mqtt-publish-format-results.json), [early-error candidate](mqtt-publish-format-rejected-cuts-second-proof.patch), [isolated strlen declaration edit](mqtt-publish-format-strlen-header.patch). Replay drivers are `verify_mqtt_publish_*.py` and `verify_mqtt_strlen_body_final.py`; use `--help` and fresh output directories.
