This is a prospective lane-private adapter, not an integrated or accepted proof
runner. It has not yet been used for a target analysis.

The setup must be one successful catalog-checked, original-body ACSL Importer
zero-goal parse. Its original C view, resolved interfaces, actual dependency
audit, effective contracts, catalog/runtime inputs and every before/after hash
remain immutable. A fresh complete outer capture must contain those inputs and
the adapter. Each invocation starts a new Frama-C process with the same frontend,
same actual C sources and same imported interfaces, fresh cache/state/output
paths, and an explicitly restricted analysis argument list. Dependency closure
and hashes are checked again afterward. No normalized C or saved state is run.

Only analysis selection changes are supported. CPP/machine/type profiles,
annotation payloads, extra sources, inlining, loaded states, extra drivers and
unknown selectors are rejected. A different profile or source requires a new
full importer setup. Actual configured Why3 files must be present in the new
outer capture. The default/extra config/runtime discovery is still the outer
wrapper's responsibility.

`reuse-run.json` is deliberately distinct from the original importer's
`run.json`: catalog normalization is not represented as having rerun. Raw
nonempty WP JSON, Eva/From properties, effective controls and final input freezes
are still required. A process exit of zero is not proof acceptance. All prior
packages keep their original commands and provenance.

`test_replay.py` contains synthetic runner guard tests only. A future target must
also calibrate actual materialization/source/profile identity before adoption.
