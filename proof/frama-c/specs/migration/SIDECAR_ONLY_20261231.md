# Production function contracts now live only in sidecars

The user requested removing contracts embedded directly in production source.
12,668 function-contract sites were removed from 931 C/H files. Their existing
ACSL Importer `.acsl.in` templates are byte-for-byte unchanged.

| Repository | Modified production files | Externalized function-contract sites |
| --- | ---: | ---: |
| CycloneTCP | 927 | 12,658 |
| Common | 2 | 6 |
| CycloneCRYPTO | 2 | 4 |

The post-migration census finds zero inline production function contracts.
It retains 1,116 other annotations: 406 loop annotations, 376 assertions,
308 callback `calls` annotations, five ghost annotations, one inductive
definition, nine predicates and eleven logic definitions. CycloneSSL had no
inline annotations. The 44 catalogued reusable proof/model files (103 function
sites) retain their compatibility annotations; immutable investigation archives
and unreviewed candidate packages were not rewritten.

Catalog schema 2 records clean-source hashes and reversible insertion anchors.
The importer reconstructs each original annotated frontend exactly from its
sidecar before resolving profiles and formal names, then imports the resolved
interfaces into the disposable original-body view. Original contract spans refer
to the reconstructed frontend; clean-source insertion anchors are separate.
Model-override detection inspects reconstructed sources too, so removing inline
comments does not bypass that guard. Ordinary direct Frama-C commands on bare
production source no longer load these contracts implicitly.

Physical newlines and line splices remain to preserve preprocessing boundaries
and source line numbers. Directive-embedded contracts are rejected. Two driver
headers received a follow-up separator-whitespace correction, with unchanged
newline counts/tokens and exact reconstruction. No executable C repair is part
of this migration. All existing production repairs remain in place.

## Validation and qualifications

- All 975 catalog source bindings and 12,771 total function sites validate,
  including the 103 retained proof/model sites.
- All 931 modified sources preserve executable lexemes; sidecars reconstruct
  their prior annotated bytes exactly. The production source gate matches the
  upstream baseline plus the already pinned implementation repairs.
- GCC preprocessed output is byte-identical before/after for `cpu_endian.c`,
  `http_common.c`, `coap_option.c` and `oid.c` under the recorded native profile.
- Tests cover stale sources/templates/anchors, recovery/concurrent edits,
  conditional clauses, parameter-name merging, literal/token boundaries,
  native line numbers, directive attachment and the reconstructed model guard.
  A fresh sidecar-only Frama-C Importer/Qed roundtrip passes.
- The broader HTTP smoke replay remains blocked during normalization by an
  annotation parse error at `core/net_misc.h:103` in its recorded profile. It
  consumes byte-identical reconstructed pre-migration annotations. The initial
  missing GCC-major-define attempt and subsequent diagnostic are preserved;
  neither is counted as a successful HTTP replay or proof.
- The 239-variant discovery index was rebound only after checking that its
  definition identities/signatures and all candidate artifacts were unchanged.
  No new variant was implicitly selected or accepted.

The old character-concatenation token hash could conflate `a++ + b` with
`a + ++b`. Current preservation checks serialize separate C lexemes. Historical
`source_tokens_sha256` values remain historical; schema 2 adds an explicitly named
lexeme hash. This correction does not retroactively strengthen prior evidence.

Failed preparation tests remain qualified: the first recovery test exposed a
fresh-directory/resume conflict; another run rejected concurrent cache drift;
a later test expected a pre-normalization postcondition instead of Frama-C's
equivalent `\old` form. Corrections were rerun in fresh tests. A read-only
investigator review found the newline/directive and model-override issues before
production migration; both have regression checks. No failed attempt is counted
as a proof success.

This is specification-layout and tooling validation, not a new whole-library
proof. Existing review/acceptance decisions and source-bound historical proof
results are preserved. Future investigations must snapshot the new importer and
schema-2 catalog together, and reconstruct temporary compatibility views where
legacy generators require inline interfaces. Never restore permanent production
mirrors.

## Recovery and evidence

External archive: `/home/moy/framac-proof-evidence/sidecar-only-20261231/`.

- `migration/`: initial complete before/after payloads, catalogues, recovery plan
  and completion receipt.
- `layout-02/`: the two-header whitespace follow-up and successor catalogue.
- `native-before/`, `native-after/`: exact compiler commands and outputs.
- `annotation-census-after.json`: remaining production annotation categories.
- `discovery-rebind/`: unchanged-candidate lookup rebinding.
- `validation/`: preparation failure summaries and saved tool versions.
- `http-import*`: the qualified full-module smoke attempts and exact commands.
- `final-source-manifest.json`, `RESULT.json`: final source hashes, line-count
  checks, validation summary and remaining replay limitation.

Use the [documented importer commands](../README.md) for new analysis. Recovery
plans cover ordinary process interruption, not filesystem-wide atomicity or
power-loss durability. After a later source/layout revision, do not resume an
older plan over it: mismatching hashes must remain an explicit refusal.
