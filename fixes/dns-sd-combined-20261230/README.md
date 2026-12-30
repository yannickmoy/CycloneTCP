# DNS-SD formatter repair integration

Five confirmed repairs are applied: propagate zero encoder results in service-enumeration PTR, PTR, SRV, TXT and NSEC formatters, and include the five bitmap bytes in NSEC capacity checking. Existing capacity-error precedence and partial-output behavior are retained.

Main `dns_sd/dns_sd_responder_misc.c` exactly matches the independently composed and natively tested aggregate. Only the five formatter definitions changed. [The combined patch](implementation.patch) and [record](record.json) identify exact before/after hashes. The approved-baseline materializer includes the pinned patch; the one changed catalog source binding was refreshed without changing any of the 975 interface templates.

Combined native validation completed 1,591 exact commands, 46 positive fixture programs and 173 expected abort controls across original/aggregate, plain/sanitized variants. The coordinator rehashed all 98 reusable assets and 18,294 evidence files, checked the exact schedule and every recorded oracle, and matched the integrated source to the tested aggregate. Original positive fixtures include reproducing known original defects, not asserting original correctness.

The 31 policy and 15 feature tests and full production-token guard pass after integration. [Revalidation inventory](revalidation.json) returns 28 affected queue rows to investigation; final independent WP, Eva→WP and caller/helper closure remain pending. The reference closure is lexical, not a complete resolved callback graph.

Scope remains finite native ABI/library/alias/lifetime evidence. Malformed-registration fixtures retain an exact-typed abort-only Goodbye exclusion with direct and reached controls; SRV's malformed host fixture calls the formatter directly. Historical formal results are not transferred. Reviewed/accepted/certified remain false.

Reusable replay package: `proof/frama-c/specs/runners/packages/dns-sd-combined-repairs` (final portable assets03). External evidence: `/home/moy/framac-proof-evidence/dns-sd-combined-integration-20261230/worker`; coordinator checks are in its sibling `coordinator/` directory.
