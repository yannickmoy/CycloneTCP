# OID subidentifier capacity guard

Applied an overflow-safe capacity check in local `CycloneCRYPTO/encoding/oid.c`:
reject a cursor beyond capacity, then compare encoded width with remaining space.
This is a serialization implementation repair used by CycloneTCP's MIB wrappers.
It does not concern cryptographic algorithms or their security.

The [original finding](../../proof/frama-c/codebase/MIB_OID_ENCODE.md) includes an
actual-body ASan underflow when a wrapped cursor bypasses the old addition check.
Normal callers and their storage requirements remain distinct from that direct-call
diagnostic. Cursor/output overlap still requires separation; no general overlap
policy is introduced. Matching C/H helper and wrapper capacity specifications now
use mathematical sums, and previous proof results need revalidation.

[changes.patch](changes.patch) is relative to the workspace parent and includes
the helper implementation plus matching annotations. [record.json](record.json)
binds original/current source and the fresh native result. The copied runner builds
actual helper and MIB translation units with ASan/UBSan. Its independent base128
oracle checks4,719,057 calls, all16-bit values, all three wrapper entry points,
32-bit boundaries, buffer/cursor preservation and SIZE_MAX rejection. A separate
NULL-output error case passes. These are finite native checks, not a new formal
certificate or a claim that arbitrary pointer aliases are valid.
