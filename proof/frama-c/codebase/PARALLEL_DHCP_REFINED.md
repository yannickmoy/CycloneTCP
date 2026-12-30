# DHCP guarded error-domain refinement

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

The refined dhcpAddOption candidate removes unnecessary storage requirements from early returns. The coordinator reproduces151/165 independent target goals, all nine specified postcondition goals, actual-body contexts and native/negative controls. Fourteen target obligations remain unresolved, and the candidate remains reviewed=false and uncertified. Production C/H and installed models are unchanged.

Six behaviors follow the actual order of checks: NULL message/count, short count, NULL positive-length payload, oversized nonnull payload, nonwrapping capacity error and append. Only a count actually read must be readable/initialized. Writable count/tail and separation requirements apply only to append; readable/initialized payload is required only for a reached nonempty copy. Read-only early-error counts and unused payload pointers are retained.

When capacity arithmetic is reached, the caller must still establish *messageLen <= SIZE_MAX - sizeof(DhcpOption) - optionLen. The implementation does not validate this assumption. The SIZE_MAX/zero-payload wrap control still produces an actual ASan write before the allocation and remains outside the declared domain. No executable fix or remote-reachability claim is made.

Append requires only its written tail, count/tail separation and source/copy-destination separation. A244-byte allocation and source/header alias are exercised. Source bytes are still required initialized on entry even where header aliases are overwritten before copying. Tail-only allocation/provenance obligations remain open, so this is not a complete C API-domain proof.

| Check | Worker evidence | Coordinator replay |
| --- | --- | --- |
| Independent target |151/165;RTE17/23|Same exact nonempty schedule and failures|
| Specified postconditions |9/9|9/9|
| Independent constructed callers |110/138;caller RTE13/13|120-second wall timeout after138 goals announced; no complete JSON or partial success count|
| Actual append Eva context |44 target Valid;30 caller Valid|Same|
| Actual error Eva context |22 target Valid/1 Unknown/22 Dead;91 caller Valid/2 Unknown|Same|
| Native original/refined |1,270,008 calls per build|Same, ASan/UBSan|
| False postcondition |0/1 in corrected standalone control|0/1 in complete corrected runner|
| Missing requirements |22/36|Same intended requirements remain unproved|

The remaining target goals are six pointer/memory/initialization RTE obligations, three memcpy requirements and five append frames. Green postcondition goals do not discharge these prerequisites. The worker's caller result remains separate from the coordinator timeout. The budget was not increased and missing JSON is not counted as a proof.

The error caller does not reach append; its22 Dead target rows are excluded from coverage. It retains three pointer representation/comparison Unknowns across target/caller for an unconstrained unused payload. No proof over all arbitrary pointer representations is claimed. The separate append fixture validates its own actual-body accesses and requirements. No From clauses were proposed or checked. The existing memcpy/string specification remains an external model assumption; no Bytes result is accepted.

Both native builds execute the unchanged body over the original length/payload/code/offset matrix plus read-only counts, NULL/short/NULL-payload/oversize precedence, unused integer-pointer and one-past representatives, large nonwrapping counts, narrow allocation and source/header alias. Whole-buffer/count frames pass. Original/refined source tokens and preprocessing match; enabled client/server translation units pass matching pointer/prototype warning-as-error checks. These finite native observations do not remove formal pointer-model gaps.

Earlier private include attempts merged old header assumptions and were rejected. The corrected -iquote view is parsed and checked for all six behaviors and absence of old value_storage/bounded_length clauses. The first false-control invocation produced two schedules and is retained as rejected control evidence. Its corrected one-goal selector is exercised in the coordinator's complete replay. No production contract is installed.

The worker's initial160-file evidence guard remains unchanged. Coordinator source/model manifests match before/after and are rechecked before subsequent edits; its outer capture includes402 installed-source/header/model/tool inputs. The inner runner captures333 installed theory/driver/header files. Thirty-one policy and fifteen feature tests pass after importing the maintained proof assets.

Use [run_refinement.py](parallel-dhcp-refined/run_refinement.py) from an isolated CycloneTCP checkout with --run FRESH_LOCAL_DHCP_BASELINE --out FRESH_OUTPUT --assets pointing to [the bundle](parallel-dhcp-refined/WORKER_HANDOFF.md). It uses the supplied views without installing annotations. Patches against both the initial candidate and captured dirty baseline are retained. The [integration index](parallel-dhcp-refined-results.json) preserves both worker and coordinator outcomes. The earlier [initial DHCP/DHCPv6 investigation](PARALLEL_DHCP_RESULTS.md) remains available; this refinement updates one existing target and does not decrement the remaining-target count.
