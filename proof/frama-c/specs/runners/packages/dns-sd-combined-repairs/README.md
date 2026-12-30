# Combined DNS-SD formatter repair regression

This package composes the five independent PTR, enumeration PTR, SRV, TXT and NSEC implementation patches against their exact common original. It runs actual native formatter/helper bodies from a fresh current-source snapshot. Main production integration and proof acceptance remain coordinator-owned.

Reusable fixture C, profiles, recipe/oracle metadata and runners belong here. Snapshot copies, generated plans, dependency lists, compiler output, binaries, negative diagnostics and reports belong at an explicit external output. Historical logs are not copied into this source package.

Preparation:

1. `export_fixtures.py --worker <historical-worker> --destination <fresh-assets>` copies exact final native fixture sources/profiles and derives portable original/repaired test recipes. Historical scoped duplicate legs are omitted. Golden output hashes are regression expectations, not reused outcomes.
2. `compose.py --root <current-CycloneTCP> --fixes <worker-fixes> --out <external-composition>` independently replaces each named definition, checks that each individual repair changes no other bytes, snapshots original and aggregate project/dependency sources, and records the exact combined hash/patch. All five before-files must equal current main at that instant. It does not modify main.
3. Native readiness and execution use only frozen snapshot inputs. Actual GCC-M dependencies must be discovered and hashed before compiling/executing fixtures, and verified again afterward. No successful callback/network providers are introduced. Existing malformed-name fixtures have one exact-typed abort-only Goodbye wrapper with direct/reached controls; main matrix fixtures use actual helpers with no successful substitute providers.

The regression retains original versus aggregate plain/sanitized builds, valid/readonly/partial-write/error matrices, API-admitted malformed names, NSEC internal-prefix bitmap capacity checks, and existing effective negative controls. Native evidence is finite and compiler/ABI/library-specific. It does not prove general aliasing, lifetime, allocator/helper closure, ordinary network reachability or delivery. Whole-function formal results remain separately source-bound to the individual historical candidates.
