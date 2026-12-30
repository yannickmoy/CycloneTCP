# Correct encoded DNS name comparison

Status: applied to production `dns/dns_common.c`; public-header comments describe the behavior. Existing contracts and recursion limit are unchanged. Original dirty C/H bytes, exact patch, source hashes and fixture lineage are preserved. No new formal proof, network-reachability or security claim is made.

## Confirmed defects and repair

The comparator checked a root/end tag before resolving a compression pointer on the other side. Equivalent ordinary roots and backward-compressed roots/tails therefore compared unequal. It also used a string comparison for length-prefixed binary labels, so an embedded NUL discarded later significant bytes and made different names compare equal.

Resolve either compression tag before comparing end tags. Keep the existing recursive depth check, recursive call structure, compression-target bounds and inactive NULL/one-past early returns. The additional recursion needed to resolve a pointer still consumes the original depth budget; exhausted or malformed paths return -2. Label extents use subtraction bounds after advancing past the length byte, avoiding unsigned addition overflow. Compare exactly the shorter label's declared byte count, folding only ASCII A–Z, then apply label-length ordering. NUL and non-ASCII bytes remain significant, independent of libc locale. The public signature is unchanged; comparison results use the documented -1/0/1 ordering or-2 malformed/depth error.

## Regression and lineage

The original report `proof/frama-c/codebase/DNS_ENCODED_COMPARE.md` and its result JSON remain unchanged and source-bound. `original-regression.c` is extracted exactly from the historical `verify_dns_encoded_compare_native_backward.py` literal without importing or modifying that driver. `fixture-lineage.json` pins that source and the exact updated expectations; the independent iterative decoder remains unchanged.

`test.py --out <fresh-directory>` builds actual original and repaired comparator/parser bodies with ASan+UBSan, strict compiler warnings, O1/no-inline and no provider substitutes. Each matrix makes 2,441,738 calls. The original matrix reproduces 1,158 prefix/tail compression mismatches plus six backward-root mismatches and 65,228 differing binary-label pairs incorrectly equal. The repaired matrix asserts decoder agreement for those cases, 135,570 decoder/parser-accepted prefix comparisons, 16,129 ordinary ASCII pairs and all 65,536 embedded-NUL pairs, while retaining depth, cycle, NULL, one-past, self-alias and exact input-frame checks. All repaired checks pass.

The exhaustive prefix matrix includes forward pointers accepted by the existing parser; that diagnostic subset is not a claim that every prefix is a valid DNS message. Backward-root and backward-tail witnesses are separately counted. No huge virtual object, arbitrary malformed-memory pointer, general caller proof or locale/library theorem is inferred. Actual GCC-M source/header dependencies are hashed before and after the batch; this is not exhaustive SDK or installed-model capture. Earlier incomplete WP/Eva results are not transferred to the changed implementation.
