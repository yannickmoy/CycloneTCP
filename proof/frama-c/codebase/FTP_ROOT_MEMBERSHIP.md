# FTP root membership

[Evidence](ftp-root-membership-results.json), [annotation patch](ftp-root-membership-annotations.patch).

`ftpServerIsPathInRootDir` remains open at **50/52 independent goals**, including seventeen runtime/initialization checks. The two unresolved goals are scalar initialization after strlen and the empty-root return value under the existing strncmp model. Executable C and maintained library models are unchanged; the target remains unreviewed.

The contract retains empty roots with live unwritten or one-past query pointers; short terminated mismatches; bounded nonterminated mismatches; every query byte value; and root/query aliases. A nonempty matching prefix requires a readable initialized boundary byte, even when the root ends in slash: the body evaluates the query boundary first. NULL is excluded even for an empty root because the actual host strncmp interface requires a non-NULL pointer. The theorem describes this byte-prefix predicate, with no filesystem normalization or production-call reachability claim.

A new explicit requirement keeps the root terminator inside rootDir. General string validity alone did not constrain it to the declared array, as the model can see surrounding aggregate storage. This is a stronger caller obligation, not a proof hint. Maintained formal roots have lengths0..3, native roots0..63. It closes the root index bound:47/52 becomes48/52. Splitting the guarded boundary validity and initialization into two logically equivalent clauses closes two more goals. A matched no-filter-init control gives the same50/52; disabling pruning alone stays48/52. The printed obligations identify initialization filtering of the combined clause as the obstruction. The split specification and root bound were adopted in both C/H and fully replayed; no global prover option was changed.

The first combined run timed out at120 seconds. A fresh ordinary two-second portfolio completes **15/25 caller goals**, with141 Valid,15 Unknown and3 partially proven selected properties. Of sixteen assertions, ten are Valid, five Unknown and one partial. Eva alone validates ten. All three target From clauses remain Unknown. Crucially, unsupported logical string comparisons cause spurious invalid paths and stopping propagation; subsequent green assertions are not accepted as complete caller evidence. Context acceptance remains false.

Isolated external string-model experiments are retained, not adopted. An explicit strncmp zero-count postcondition closes the empty-root independent goal (51/52). Zero-count and small count1..3 byte-comparison summaries improve concrete Eva controls; adding a bounded strlen dependency summary validates two of three target From clauses. Invalid/pruned paths still remain. These experiments assume additional libc facts; they do not prove a libc implementation or establish model consistency.

ASan/UBSan pass **2,333,764 calls**: all64 root lengths and255 nonzero fill bytes; all256 boundary bytes at representative lengths; exact-size bounded mismatches at every root offset; shorter strings allocated through their NUL; every root-suffix alias; complete initialized object frames; and fresh empty-root/unwritten/one-past controls. Separate outside-contract calls trigger an ASan overread for a matching prefix without its boundary byte and a UBSan NULL argument error for an empty root. Those failures are excluded from positive counts and are direct-call controls, not production vulnerabilities established by this investigation.

Strict native caller compilation, executable preprocessing/token equality, frozen input checks,31 policy tests and14 feature tests pass. Existing strlen/strncmp specifications and generated exits/termination clauses remain external assumptions. Raw failed runs and every isolated model/source candidate are preserved.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ftp-root-membership-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ftp_root_membership_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ftp_root_membership_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ftp_root_membership_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ftp_root_membership_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
