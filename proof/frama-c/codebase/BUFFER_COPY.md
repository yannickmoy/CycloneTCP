# Multipart copy: invalid destination offset

`netBufferCopy` closes **116/116 independent goals**, including70 runtime checks, when the destination offset is at or beyond all destination data. It returns `ERROR_INVALID_PARAMETER`, terminates and writes no memory. Production sources remain unchanged. Active copying remains unproved.

Only destination chunk count and active lengths need be readable and initialized. The contract bounds every prefix sum by the initial offset, retaining all uint32 counts and size_t offsets/lengths. It requires no payload storage, destination writability, capacity/address/size initialization, or source validity. NULL and self-aliasing sources remain allowed.

The original three loops and memcpy remain. Two prefix hints and two path exclusions are proved; the latter establish that source and payload operations are unreachable in this scope. Existing recursive sum logic is reused without a new axiom or lemma. Warnings in excluded pointer/copy paths do not certify the general byte model.

Both full caller attempts abort on flexible-array translation without a WP report. Target-only mixed replay closes9/9, with six assertions and one valid dependency clause, but its nonempty prefix precondition remains Unknown at call and declaration. Empty replay closes7/7, all five target call preconditions,three assertions and the dependency clause. These are explicitly limited caller results.

**1,179,650 scoped native calls** pass ASan/UBSan, covering exact/end-plus-one/SIZE_MAX offsets,full-width length patterns,NULL/self sources and read-only or partially initialized empty buffers. Complete metadata frames are compared. Another131,072 active-copy/invalid-source diagnostics pass separately, using original code and libc memcpy with no omissions or traps. Three strict callers,one rejected false post,body/preprocessing audits,stable inputs and31policy/15feature tests pass. The42/75 baseline is Qed-only.

[Evidence](buffer-copy-results.json); [candidate and replay patch](buffer-copy-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_buffer_copy.py --run proof/frama-c/codebase/out-net-mac-third --scope invalid-dest --out FRESH_MIXED
python3 proof/frama-c/codebase/verify_buffer_copy.py --run proof/frama-c/codebase/out-net-mac-third --scope invalid-dest --context empty --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_buffer_copy_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
