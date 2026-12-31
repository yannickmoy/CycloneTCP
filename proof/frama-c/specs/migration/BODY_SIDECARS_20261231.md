# Body and global annotation sidecars — 2026-12-31

The production migration now includes 1,111 non-ghost annotation blocks in 204
C/H files, in addition to the earlier function-interface migration:

| Kind | Blocks |
| --- | ---: |
| Loop annotations | 406 |
| Assertions | 376 |
| Callback-target (`calls`) annotations | 308 |
| Logic definitions | 11 |
| Predicate definitions | 9 |
| Inductive-definition blocks | 1 |

The canonical catalog has 976 sources and the same 12,771 function-contract sites.
`CycloneCRYPTO/encoding/asn1.c` is the new body-only source entry. The 239 existing
investigation variants and all definition-contract records are unchanged; their
discovery index was rebound only after that comparison.

Five ghost-C blocks remain in production: three in `core/ip.c` and two in
`snmp/snmp_agent_message.c`. These conditional proof-helper calls are explicit
bootstrap code, not falsely described as importer annotations. Existing reusable
proof fixtures/models and private unreviewed packages retain their compatibility
annotations pending the already authorized review-time migration. Frozen evidence
and historical acceptance records were not edited.

## Storage and actual consumption

The `.acsl.in` files append source-bound body/global sections to their existing
function-interface templates. They retain original comment bytes, macro context
and conditional guards. Their placeholder selectors must be resolved; never feed
these templates directly to `-acsl-import`.

Catalog schema 3 adds `annotation_layer`, which reconstructs the prior
interface-stripped source first. The existing function anchors then reconstruct
the complete original annotated frontend. All source/template hashes, comment
hashes, executable lexeme boundaries and physical line counts are checked. The
templates intentionally preserve trailing comment whitespace; `.gitattributes`
disables end-of-line conversion and only the trailing-whitespace warning for this
lossless template subtree.

The integrated original-body runner now:

1. Reconstructs and normalizes the actual profile with an empty importer input, so
   the importer's own frontend loop transformations are present in the reference.
2. Adds source-bound labels only in disposable views and compares normalized C
   and ACSL against that reference. An unsafe insertion into an unbraced control
   arm is rejected.
3. Resolves loop selectors from the normalized profile and assertion/callback
   selectors from the witnessed labels; emits logic before its uses.
4. Removes matching inline function/body/global annotations from the analysis
   view, retaining original libc/model paths and explicit ghost bootstrap.
5. Imports the concrete `.acsl`, reprints the effective annotated program and
   checks bodies, interfaces, logic and attachments before any analysis.

The final comparison rejects missing/moved annotations and duplicate function
interfaces. It is intentionally conservative: equivalent but differently printed
ASTs may need a dedicated recipe. Calls lowered into compound blocks, local logic,
model-body specifications and ambiguous source/function identities can block the
generic path. A blocker never authorizes omission of a specification. The
explicit generated-candidate path remains a separate qualified compatibility path.

The [ACSL Importer manual](https://frama-c.com/download/frama-c-acsl-importer-manual.pdf)
documents body selectors and global specifications. The executable controls here
use the locally installed Frama-C 33.0 and captured plugin/runtime identities,
rather than assuming every feature of the current online manual is installed.

## Validation and evidence

Archive: `/home/moy/framac-proof-evidence/body-sidecars-20261231/`.

- `migration/plan.json` pins complete before/after source, template and catalog
  payloads before replacement. SHA-256:
  `1abed231717f1a946d2d14a82317bf7db711ccc8d5371fa0e680e0622fef7014`.
  Per-file replacement supports checked process-interruption recovery; it does
  not claim filesystem-wide atomicity or established power-loss durability.
- All 976 catalog entries reconstruct; the 204 changed production files preserve
  executable lexemes and physical line counts. A full production census finds
  only the five explicit ghost blocks. The upstream-plus-approved-fixes token
  gate passes.
- Native preprocessing is byte-identical before/after for HTTP common, CoAP
  options, ASN.1 and OID translation units in the recorded profile.
- Real importer controls cover logic, inductive predicates, nested loops,
  assertions and callback targets. Negative controls reject a moved assertion,
  unsafe control-arm insertion and duplicate function interfaces. The full
  28-test regression suite passed. After the subsequent extractor/model-selection
  repairs, nine affected tests passed, including the complete imported-body
  fixture. These overlapping suites are not 37 distinct tests.
- A bounded investigator review found the duplicate-interface comparison gap;
  it was fixed and regression-tested. That review did not establish a real
  Frama-C bypass or certify the migration.

## Production replay blockers

The ASN.1 translation-unit replay is **not validated for analysis**. Its first
attempt (`asn1-import/`) exposed the extractor treating GNU `__attribute__` as a
function name. Balanced attribute masking now identifies the real declarator
while preserving signature text and offsets, with regression controls.

The corrected private-tool attempt (`asn1-import-02/`) reached real import, then
the strict comparison rejected differing interfaces and logic. It also exposed
an older selection bug: merely cataloguing an inactive alternative model could
suppress production imports for `swapInt16`/`swapInt32`. The runner now considers
only model files in the actual frontend closure, with an explicit regression.

Attachment-only diagnostics (`asn1-attachment-03/` and `-04/`) retained all
normalized function names and reproduced bodies and C declarations, but they
are broader diagnostic selections, **not successful canonical runs**. Interface
and logic comparisons still reject typedef expansion, for example `uint64_t`
versus `unsigned long`, and the retained/imported `strtok_r` specification needs
an explicit library-ownership binding. Replaying current ownership selection on
the captured profile reports `strtok_r` as unmapped
(`current-tool-profile-blockers.json`). Do not bypass these checks or substitute
the broader diagnostics for an actual source-bound importer replay. The prior
HTTP profile's pre-import annotation parse failure is also still historical and
unresolved; this migration does not erase it.

The source representation is migrated. Full per-profile consumption/revalidation
remains work for each affected recipe, with these generic-runner blockers visible.

Conversion and successful import are not proofs of these functions. Every
affected proof still needs its own final source/profile-bound replay; existing
partial results, assumptions and review/acceptance decisions are unchanged.
