# FTP root stripping helpers

[Evidence](ftp-root-strip-results.json), [annotation patch](ftp-root-strip-annotations.patch).

`ftpServerStripRootDir` and `ftpServerStripUserRootDir` each remain open at **27/29 independent goals**, including six runtime/initialization checks. The two unresolved goals are scalar initialization after the strlen calls. All stated return-value cases, string validity and per-case returned-string initialization guarantees pass under the library contract. The two bodies were compared after parameter renaming, but each received its own proof and caller runs.

These functions use lengths: roots of length zero or one return the original path; otherwise a longer path returns path plus the root length; the remaining cases return a static `"/"`. The contract describes that behavior even for nonmatching prefixes. It is not a path-prefix or filesystem validation theorem. Both inputs must be valid initialized strings; unrelated context fields and string suffix storage may remain unwritten. No size_t-to-uint32 restriction or source separation is introduced. Root/path and root-suffix aliases are retained.

Each ordinary caller gives **17/18 supplemental WP goals, 118 Valid/two Unknown/one partial selected properties**. Of eighteen assertions, sixteen are Valid, returned-string initialization is Unknown, and a source-frame assertion is partial. Eva alone validates thirteen. The single target From clause remains Unknown for both functions. Neither independent nor context acceptance is claimed.

The initial universal initialized-return-string postcondition gave 24/27 independent goals. Distributing the same guarantee over the three complete/disjoint cases proves every case and yields 27/29. That equivalent specification was adopted in declarations and definitions and fully replayed. Three additional branch-local caller initialization assertions all prove in isolated callers, but the merged assertion still does not: 20/21 goals. Those caller hints are not adopted.

An isolated one-line bounded strlen dependency summary does not close the target From clauses, including simple fixed-length controls. Repeating indirect root-byte and path-pointer dependencies already permitted by direct terms, together with the bounded summary, validates the isolated identity case. The full mixed caller still remains Unknown. Raw callwise/global summaries retain joined string regions, including trailing context fields in the full caller. Neither dependency candidate nor library model is adopted, and no deployed strlen implementation is claimed proved.

ASan/UBSan native checks pass **677,282 calls per helper, 1,354,564 total**: all 255 nonzero byte values, root lengths 0..63, nine path lengths through 255, every root-suffix alias offset, complete source/context frames, and fresh-context/read-only-input calls. Formal callers additionally retain arbitrary zero bytes within bounded input prefixes. These finite checks do not enumerate full size_t string lengths. Isolated identity/suffix/fallback controls validate their genuine result and all call preconditions, then reject a deliberately false NULL result.

The first two attempts failed before proof: an incorrect backslash on the named library predicate, then an implicit array-to-pointer conversion rejected by ACSL. Both logs and source snapshots are retained; waiting companion launchers were stopped before their drivers began. Corrected annotations use valid_read_string and explicit rootDir+0 pointer arguments. Executable C is unchanged.

The existing string model and Frama-C-generated strlen termination/exit clauses remain external assumptions. Static slash arrays are analyzed with constant initialization enabled. Strict native caller checks, token/preprocessing equality, frozen input checks, 31 policy tests and 14 feature tests pass. No installed model or maintained libc model changed; both registry entries remain unreviewed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ftp-root-strip-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ftp_root_strip_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ftp_root_strip_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ftp_root_strip_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ftp_root_strip_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
