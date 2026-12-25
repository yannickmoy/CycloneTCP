# FTP NOOP and SYST fixed responses

[Evidence](ftp-fixed-replies-results.json), [annotation patch](ftp-fixed-replies-annotations.patch).

**ftpServerProcessNoop and ftpServerProcessSyst each pass 8/11 independent WP goals and remain unreviewed.** Their three postconditions remain open: initialized response prefix, exact bytes and final NUL. Each caller replay passes 6/8 supplemental goals, with thirty Valid and three Unknown selected properties. Each From location remains Unknown. These are incomplete proofs under existing libc specifications.

The functions copy `200 Command okay\r\n` and `215 UNIX Type: L8\r\n` respectively. The contracts require only writable response prefixes of nineteen and twenty bytes including NUL. Previous response/connection initialization is unnecessary. The param argument is unused: NULL, aliases of response, initially unwritten bytes, one-past pointers and read-only strings are retained. The rest of the response buffer, connection metadata and other memory must remain unchanged. No responseLen/responsePos update is claimed or performed.

The first specification used an indexed logic string literal, which WP hid as an unsupported term. It was replaced by equivalent numeric byte equalities; no required output property was dropped. Enabling constant initialization supplies literal contents and closes the initial literal-validity/copy-capacity goals. The current existing SMT strategy completes without selected union/cast, implicit-separation or unsupported-string warnings. Each target has one generated pointer-value RTE obligation; it passes. Earlier runs remain recorded at6/11 each.

The existing strcpy model states strcmp(dest,src)==0 and the copied range frame, but does not state destination initialization. A small isolated control proves all seven goals for an explicit complete two-byte C copy, while library_copy passes7/8 and an intentionally partial copy3/4; only initialization remains open in each of the latter cases. This supports the missing initialization-postcondition diagnosis, not a proof of the installed libc or global model consistency. The first control had a clause-order parse error; its corrected replay and both records are retained.

A checked response-length hint was tested in token-identical source views. Passing an array term directly to the logic strlen caused a Why3 list/function type mismatch. The corrected explicit address form removes that error, but its own length assertion remains unproved; it closes the terminator only conditionally and was not adopted. Exact contents still remain open separately from initialization. No library specification or axiom was strengthened. The installed reference strcpy C body was inspected but is not used as a substitute for the system libc.

All twenty-four caller assertions pass in combined analysis; Eva proves twenty directly and WP closes four arbitrary metadata/suffix preservation checks. Unproved target postconditions remain separate. From reports dependency on the private source literal through strcpy, which the input-independent result specification does not validate. No artificial input dependency or precondition was added to hide this model limitation.

Native ASan/UBSan tests pass **18434 calls**, 9217 per function: 256 full byte patterns, three object-array positions, six unused-parameter shapes and two repeats (9216), plus an initially unwritten destination. Exact reply bytes including NUL and complete object-array frames are checked using the original code and libc. Finite controls complement but do not replace the missing proofs.

Two strict native caller checks, production token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests pass. No executable C or installed model changed. The actual libc body is not verified; existing strcpy termination/no-exit defaults are explicit external assumptions.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ftp-fixed-replies-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ftp_fixed_replies_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ftp_fixed_replies_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ftp_fixed_replies_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ftp_fixed_replies_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
