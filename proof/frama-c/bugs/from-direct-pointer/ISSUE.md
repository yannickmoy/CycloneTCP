# From dependency validation requires redundant indirect pointer dependency

## Reproduction

Attached `repro.c` returns `data + data[0]` from a 256-byte initialized array.
Run `reproduce.py` with Frama-C 33.0 Arsenic or 34.0 Selenium on Linux x86_64.
Exact commands, version, source hash, logs and CSVs are in the evidence folders.
No external prover or modified libc model is required.

| Variant | Dependency clause | Observed From property |
| --- | --- | --- |
| direct | `data, data[0]` | Unknown: cannot validate indirect dependencies |
| redundant | `data, data[0], indirect:data` | Valid |
| missing_offset | `data, indirect:data, indirect:data[0]` | Unknown: missing direct dependency |

From's computed dependencies for the ordinary implementation include
`indirect: data; direct: data; data[0]`. The direct form should already permit
indirect dependence according to the official indirect-assigns tutorial.
Is this a validator defect or an undocumented change in the interpretation?

## Impact and workaround

Pointer-returning parsers and cache lookups can retain Unknown `\from` properties
with correct direct dependencies. Explicitly repeating the implicated inputs as
`indirect:` validates this reduced example. Do not blanket-convert dependencies:
the omitted offset-byte control is a genuine specification error, and ordinary WP
does not verify it. This report does not claim that an unsound contract was accepted
by From. Local draft following the official bug-reporting guidelines; not submitted.
