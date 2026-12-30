# Relation to the Modbus investigation

The original target is `modbusServerParseRoleOid`, with a modular
`asn1ReadTag` contract, Bytes, and a five-second prover limit. Its generated
source and reports are preserved in:

```text
../../codebase/out-modbus-role-array-cast-20261229/
```

The assertions identify `tag.value == data+2` and `tag.length == data[1]`.
The remaining assertion compares the buffers using
`memcmp{Here,Here}((char *)connection->role, (char *)tag.value, tag.length)`.
The original combined Eva/WP result is 6/8, with that assertion and the final
copied-content postcondition timing out. It has no recorded Why3 type error.

Reduction experiments removed the protocol, includes, parser loops, and array
layout. A plain copy with stock string.h proves; an initialized descriptor and
an array-field destination also prove. Initialization tracking alone did not
reproduce the failure. Making the descriptor initializer's frame conditional
exposed the separate internal translation failure documented here.

`context.c` preserves more of the original structure: a two-byte header, an
initializer with success/error returns, the `length > 0 ? 0 : -1` descriptor
range, and a guarded copy of at most 32 bytes. It also triggers a Why3 error.
On both tested versions its conditional frame gives 17/21 goals; the direct
frame control proves 21/21, including the parser body and copied-content check.
The primary `repro.c` removes the header and error paths and uses a non-null
source condition to retain the conditional-frame effect. The two conditional
expressions are not asserted to produce identical original obligations.

The direct-frame variant is a control for these reductions, not a proposed
drop-in contract for `asn1ReadTag`. The original contract allows a zero-length
call with a null output pointer, which needs a suitable guarded frame.

## Follow-up: applying the workaround to the original proof

The original caller was retried with Bytes and a five-second timeout using
three callee-frame variants: behavior-specific direct fields only,
behavior-specific whole-object frames, and the exact global `assigns *tag`
replacement. All three combined Eva/WP runs remain at 6/8, with timeouts on
`role_copy_contents` and the final copied-content postcondition. The caller's
source, comparisons, memory labels, and executable C were unchanged.

The exact global whole-object variant also passed a separate Eva check of
`asn1ReadTag(NULL, 0, NULL)`: four valid call preconditions, a valid error-result
assertion, and no alarms. These are scoped caller/context checks, not a new
universal callee proof. The shared contract was restored after the unsuccessful
experiment. Thus the workaround fixes the reduced translation error but does
not resolve the original timeout.

Local replay commands, hashes, and results for this follow-up are retained in
`/home/moy/framac_modbus_role_direct_frame_20261229/`.

Raw exploratory files are retained locally under
`/home/moy/framac_memcpy_memcmp_reduce_20261229/`. They are not dependencies of
the shareable reproducer. The accepted, source-hashed runs are those inside
`evidence-33/` and `evidence-34/` in this directory.
