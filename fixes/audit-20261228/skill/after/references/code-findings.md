# Track code findings independently of proof progress

Use the project's existing dedicated finding directory. If its location is unclear,
search project instructions, indexes and prior handoffs, then clarify the path while
continuing the audit. When the user requests direct implementation fixes, perform
the authorized repairs in the actual project and local dependencies, and register
their rationale and validation in its `fixes/` directory. Do not replace authorized
repair work with a list of proposals. Do not silently create a competing index. Keep production-code
findings separate from analyzer/model reproductions and proof-tooling repairs.

At each handoff, reconcile its code-fix candidates with that directory. Link an
existing stable finding ID, add a new record, or explain why the observation does
not establish a code defect. Deduplicate by root cause and affected implementations,
not by the number of proof runs. Include pending worker submissions; do not wait
for a successful proof or main integration to report a concrete defect.

Each record should use the [finding template](../templates/code-finding.md): exact
function/source identities and hashes, compiled profile, triggering state, violated
requirement, actual evidence, scope, proposed repair, status and validation still
needed. Distinguish an unapplied proposal from an applied repair and a verified
repair. Link the original report/raw evidence rather than rewriting sealed artifacts.
Record an explicit audit cutoff: an index of known findings is not a claim that all
remaining functions have been examined.

## Classify evidence before recommending a fix

- **Confirmed implementation defect:** a checked source argument or actual-body
  counterexample establishes the violated requirement. A reached analyzer alarm
  must be assessed for model and caller assumptions before that classification. Say which kind
  of evidence exists; a guarded diagnostic is not a crash of unmodified production.
- **Source-derived candidate:** the operation appears wrong, but profile, reachable
  state, intended requirement or runtime evidence still needs checking.
- **Outside-contract diagnostic:** identify the violated requirement and whether
  actual callers can supply that state. It may justify defensive hardening, but it
  does not automatically establish a valid-input failure or remote reachability.
- **Configuration/build problem:** distinguish unsupported feature combinations and
  inconsistent verification ABIs from defects in a supported production profile.
- **Tool/model limitation:** Unknown, missing reports, timeout, translation failure,
  unsupported checks and unproved library contracts alone are not C defects.
- **Applied repair:** retain the old evidence and record the precise patch/baseline,
  fresh regression results and residual proof obligations. Do not relabel an old
  failing-source observation as a result for the repaired checkout.

A legitimate API case must not be excluded just to make a proof green. A diagnostic
with one element, NULL callbacks or an unreachable branch can witness a defect;
its simplified contract is not the general API specification. A later general proof
must restore accepted quantities, success/error paths, ordinary callbacks and their
effects/termination obligations.

## Recurrent checks from investigations

For callback output parameters, require initialized output on success and guard every
conversion/use on that success. Preserve the existing unlock/cleanup/error path.
For unsigned capacity arithmetic, check before addition; a proposed subtraction-based
guard must first establish that the minuend is large enough. A green test oracle
that reproduces wrapping behavior does not establish protocol correctness.

When termination is required, do not replace it with `terminates \false` or a
narrow predicate solely to remove obligations. Compare counter width with the
length type; a `uint_t` loop over `size_t` can wrap on a wider ABI. Logging backend
termination must be proved or explicitly required by the environment. A conditional
caller proof does not prove that the actual backend meets that requirement. Inspect
normalized variadic declarations: they may not inherit the original function's
termination contract.

For logging/callback paths, entry validity does not establish lifetime across a call.
Separate cached values from later rereads, identify permitted callback mutation,
and report use-after-free witnesses with their callback assumptions. An aborting
dispatcher exclusion records the arguments reaching that boundary, not the behavior
of the excluded dispatcher. A declared one-element array is not a flexible array
merely because a test allocation reserves more bytes.

For controls, inspect the first actual fault and the target's own reached state.
Unknown preconditions, earlier invalid reads or dead successor assertions cannot be
reported as effective intended controls. Preserve complete raw property rows, including
duplicates and multiline fields. Later Valid goals can remain conditional on earlier
unresolved runtime obligations.
