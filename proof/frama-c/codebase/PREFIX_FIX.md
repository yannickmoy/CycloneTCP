# ipv4CompPrefix: applied unsigned-shift fix and targeted proof

The user-authorized change in `ipv4/ipv4_misc.c` is:

```c
mask = ((1U << length) - 1U) << (32 - length);
```

Unsigned arithmetic removes the signed-shift undefined behavior for prefix lengths
1–31. The existing branches handle lengths 0, 32 and greater than 32 before a
shift can use an invalid count. The ACSL contract remains `assigns \nothing;`,
with no precondition on either IPv4 address or the `size_t` prefix length.

Frama-C 33.0 / WP / RTE, using the documented x86_64 feature configuration,
discharges **14/14 obligations**, including **6 runtime-safety subgoals**.
No goals are unresolved and no blocking model/dependency warnings occur. The
selected function is present, native syntax succeeds, and native preprocessing
matches upstream plus the seven pinned authorized fixes. The proof covers runtime
safety and the write frame; it is not a full functional correctness theorem.

The maintained UBSan check passes on the fixed production translation unit for
all lengths 0–33 and native `SIZE_MAX` (35 cases). A temporary copy with the old
expression still fails at lengths 1, 16, 30 and 31, confirming regression
sensitivity. All **79** proof-infrastructure tests pass, including rejection of an
altered prefix-fix patch and inclusion of the new baseline in profile snapshots.

From the CycloneTCP directory, with the tools and Common revision in [README.md](README.md):

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv4 --functions ipv4CompPrefix \
  --out proof/frama-c/codebase/out-prefix-fixed-proof \
  --jobs 1 --wall-timeout 60
python3 proof/frama-c/codebase/reproduce_prefix.py
```

Both commands return 0. The proof run records exact Frama-C commands, source and
configuration hashes, the report and diagnostics. [prefix-fixed-results.json](prefix-fixed-results.json)
retains the checked summary, full WP report, proof log and native regression record.
The narrowly scoped executable change is pinned separately in
[ipv4-prefix-fix.patch](ipv4-prefix-fix.patch); the earlier six-fix baseline is unchanged.

This update replays only `ipv4CompPrefix`. The earlier whole-codebase inventory,
coverage and results remain historical snapshots with their original hashes.
No claim is made that the entire codebase was reverified after this change.
