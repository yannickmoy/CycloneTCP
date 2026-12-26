# MIB interface-count getters

`ifMibGetIfNumber` and `mib2GetIfNumber` each pass **11/11 independent goals**, including **all five generated runtime-safety checks**, under explicit contracts and the pinned Typed memory model. Their unchanged production contracts each pass only **8/13**. Both remain unreviewed because WP warns about union-field accesses; this is a qualified result, not a model-independent certificate.

The analysis view includes the actual `core/net.c` and MIB unit in one translation unit, exposing the real private `netDefaultContext` to annotations. The actual `netGetDefaultContext` body is inlined. Its original contract, which requires an unnecessarily writable entire context, is omitted only in that view. No replacement function, fake global or axiom is introduced. Native preprocessing matches the original amalgamation exactly, and both selected bodies also match their separately preprocessed originals.

The contract requires an initialized, non-null object pointer in the private global, a readable initialized `numInterfaces` field and a writable output integer. Other context fields may be uninitialized, and a read-only context is allowed. All uint32 counts remain admitted; the result uses the profile's signed int32 conversion, including negative values above INT32_MAX. Unused arguments are unrestricted. Source-count/output and ignored-length/output aliases are retained. The first independent diagnostic lacked the object-pointer requirement and passed10/11; the corrected run follows the first Eva investigation. `-wp-alias-vars netDefaultContext` prevents an implicit global-separation premise.

Combined checks pass **8/8 WP goals**, **14 genuine caller assertions**, **62 caller/builtin preconditions** and **four From clauses**. Selected properties are **120 Valid and two deliberately false Invalid/unreachable assertions**. Two named false return postconditions are separately rejected,0/1 each. Two strict native caller checks pass. Initial Eva alone leaves the full-width relational postcondition/assertion Unknown; combined WP closes them without restricting the integer range.

**917,634 ASan/UBSan calls** pass against an independent arithmetic signed-conversion oracle. Cases include65,536 full-width patterns, eight boundary values, typed packed outputs at offsets0/1/3, source-count aliases, unused private-global and read-only length aliases, read-only contexts, exact int32 output storage and full object frames. These finite checks support the interpretation but do not discharge the model warning.

Production C/H files and installed models are unchanged. The31 proof-policy and15 feature tests pass. [Evidence](mib-if-number-results.json) records commands, input hashes, diagnostics and controls; [patch](mib-if-number-proof.patch) contains maintained replay drivers. Body/context copies match the recorded `/tmp` drivers byte for byte; the final native run used the maintained driver directly.

Replay from `CycloneTCP`, using `PROFILE=proof/frama-c/codebase/out-net-mac-third` for pinned settings and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib_if_number_body.py --run PROFILE --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mib_if_number_context.py --run PROFILE --proof-run FRESH_BODY --out FRESH_CALLERS
python3 proof/frama-c/codebase/verify_mib_if_number_native.py --run PROFILE --proof-run FRESH_BODY --out FRESH_NATIVE
~~~
