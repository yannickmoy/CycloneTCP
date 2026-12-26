# Clearing borrowed multipart buffers

`netBufferSetLength` closes **149/149 independent goals**, including 73 runtime checks, for length zero and borrowed descriptors whose size fields are zero. It returns `NO_ERROR`, clears the count and every former descriptor, initializes the cleared fields, terminates and preserves the remaining memory. Production sources remain unchanged. General resizing and allocation/free behavior remain open.

The contract needs writable count/descriptors and initialized count/size fields only. Capacity, old descriptor addresses/lengths and payload storage may remain unwritten. Descriptor count retains its full uint32 domain, without an artificial cap or blanket separation. The cleanup loop maintains a cleared prefix and zero-size suffix. Original allocation/free calls remain behind proved exclusions; no new axiom or lemma is added.

Full caller attempts abort on flexible-array translation without WP reports. Mixed, single-descriptor and empty target-only replays each close 17/17. The two nonempty contexts have eight valid assertions and 12 valid target preconditions, but retain two Unknown dependency clauses for descriptor addresses and lengths. Computed dependencies include grouped SELF effects; the single-descriptor experiment does not remove them. Three other clauses validate. The empty context validates all five clauses, six target preconditions and three assertions. No full caller or general dependency certificate is claimed.

**1,179,650 native calls** pass ASan/UBSan, with complete metadata/payload frames, full-width length/capacity patterns, NULL/self borrowed pointers and idempotence. A 65,536-descriptor object starts with only size fields initialized and clears completely. Original allocation/OS helpers remain linked, with no traps or omitted definitions. Four strict callers, a rejected false post, actual-body/preprocessing audits, stable inputs and 31 policy/15 feature tests pass. The 72/127 baseline is Qed-only; its caller is diagnostic because the old contract required initialized capacity.

[Evidence](buffer-clear-results.json); [candidate and replay patch](buffer-clear-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_buffer_clear.py --run proof/frama-c/codebase/out-net-mac-third --scope borrowed --out FRESH_MIXED
python3 proof/frama-c/codebase/verify_buffer_clear.py --run proof/frama-c/codebase/out-net-mac-third --scope borrowed --context empty --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_buffer_clear.py --run proof/frama-c/codebase/out-net-mac-third --scope borrowed --context single --out FRESH_SINGLE
python3 proof/frama-c/codebase/verify_buffer_clear_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
