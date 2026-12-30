# Authorized repair baseline and proof revalidation

The user's direct-repair instruction authorized these source changes. The pinned
[implementation patch](implementation.patch) advances the previous approved
CycloneTCP baseline in34 files with changed executable tokens. Three dependency
references pin Common/debug.c and local OID C/H. [sources.json](sources.json)
records exact original/repaired hashes. Comments and candidate annotations included
in the patch do not become proof assumptions merely through baseline registration.

The integrity checker still rejects unlisted executable edits, replacement files,
changed patch bytes and changed dependency references. It retains the pinned Common
revision and annotation-only endian allowance. Source integrity passed after applying
the new baseline. Tamper-rejection tests cover the added patch and dependency pins.
The dependency references are exact reviewed source snapshots; they do not grant an
exception for arbitrary changes elsewhere in local libraries.

[revalidation.json](revalidation.json) records658 queue entries returned to
investigation,232 codebase registry entries and75 core entries marked unreviewed.
This conservative set includes changed translation units, declared helper users and
the affected BSD header family. Original metadata remains under `before-tools/`;
earlier stages and review information remain in each queue entry's history.
Transitive caller closure is not yet complete. Shared-header/backend/library changes
must be considered when any additional historical result is reused.

Core proof-status handling now respects an explicit unreviewed marker even if
scheduled goals discharge. The production inventory excludes `fixes/`, because its
original sources and regression fixtures are evidence, not new production targets.
No old theorem is relabeled as proving the repaired implementation. The Modbus
guarded-read supplement stays reviewed/accepted/certified=false.

[Final integration checks](../audit-20261228/final-checks/results.json):31 policy,
23 feature/inventory/acceptance and46 baseline/core tests pass, plus the production
source-integrity check. Initial test-fixture/legacy-encoding failures and their
corrections are described in the audit directory. These tooling tests and the
separate native regressions are not a completed Frama-C proof campaign.
