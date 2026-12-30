# Modular asn1ReadTag boundary

The user's requested boundary is implemented in verify_modbus_role_parse_masks.py.
asn1ReadTag is a normal call; only asn1CheckTag remains in the inlining list.
Eva analyzes the actual callee body; WP uses its explicit contract.
The contract is in asn1-read-tag.acsl and applied consistently to the private
header and definition by asn1_read_tag_contract.py. Production C is unchanged.

## Semantics and scope

There is no payload copy: success initializes the six named descriptor fields,
sets value to an offset inside data, and guarantees a readable initialized
payload of tag.length bytes. totalLength includes the header and is at most
input length; trailing input is allowed. tag.length need not equal input length.
Empty payloads are permitted. Error is ERROR_INVALID_TAG and may leave partial
descriptor writes. Zero input length permits null data and tag.
Requires readable initialized input, writable tag and separation for nonempty
input. A descriptor-wide initialization predicate is deliberately avoided:
field writes do not initialize structure padding.

The callee contract and loop proof admit high tag numbers and long-form lengths.
Old caller-specific assertions excluding those branches have been removed.
The caller's original low-tag-number/short-length contract and finite harness
are retained. These caller results are not a general ASN.1 role-parser proof.
The short_valid behavior gives exact header offset and decoded length; the
remaining cases have conservative effects and dependencies.

## Evidence

Final independent callee: {"exit": 0, "inputs_unchanged": true, "valid": 241, "total": 242, "open": ["typed_asn1ReadTag_ensures_success_payload_initialized"]}.
Final independent caller WP: 74/79.
Open independent caller goals: ['typed_modbusServerParseRoleOid_assert_rte_initialization', 'typed_modbusServerParseRoleOid_call_memcpy_requires_valid_src', 'typed_modbusServerParseRoleOid_call_memcpy_requires_separation', 'typed_modbusServerParseRoleOid_copied_ensures_2', 'typed_modbusServerParseRoleOid_copied_ensures_3'].
These include initialization, memcpy source validity/separation and postconditions.
Final caller combined Eva/WP: 6/7.
Open caller goals: ['typed_modbusServerParseRoleOid_copied_ensures'].
Fewer caller WP goals than the old 11/12 run result from the modular boundary;
the copied-bytes postcondition is the same unresolved property.

Caller preconditions and callee dependency clauses validate in the recorded
caller contexts. The old harness's final deliberately_false assertion remains
an intentional negative control; it is not a newly introduced program defect.
Broad helper Eva probe in v5/helper-eva reaches 94/94 statements, including both
loops. It retains imprecision alarms and unvalidated dependencies in mixed
behavior contexts (including an Invalid behavior postcondition where that
behavior may be inactive). It is diagnostic, not a complete Eva proof.
WP does not certify from dependencies: their validation is context-limited.

Native ASan/UBSan: 65,558 cases plus null/empty, including all 65,536 two-byte
headers, valid high tag numbers, maximum/overflow tag numbers, long lengths,
truncations, trailing bytes, unchanged input and payload-view checks.
Native tests use v5; executable token identity connects that body to final v5
and the original implementation. They are regressions, not universal proof.

Frama-C 33.0, x86_64, Typed, existing TLS-enabled role profile and pinned string
model. Sources and dependencies are hashed before/after each proof run. Existing
TLS callback type warnings concern other parsed functions. WP reports skipped
alignment/function-pointer RTE guards; the selected ASN.1 helper has no indirect
calls. Independent caller WP also reports the existing uint8-to-char pointer cast
model warning at memcpy; this remains a qualification of that separate attempt. Exact commands and warning logs are retained beside every result.

## Replay

cd /home/moy/framac_by_llm_project/CycloneTCP
python3 proof/frama-c/gui.py /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/codebase/out-modbus-role-parse-modular-20261229/combined/command.txt

Independent callee GUI command file:
/home/moy/framac_asn1_modular_20261229/v5/helper-independent/command.txt

Reusable generation:
python3 proof/frama-c/codebase/verify_modbus_role_parse_masks.py --run proof/frama-c/codebase/out-modbus-role-parse-baseline --out /absolute/new/output-directory

Production annotation patch (prepared, not applied):
/home/moy/framac_asn1_modular_20261229/package/asn1-contract.patch

## Attempt history and acceptance

v1: behavior-only frame rejected by Eva use-spec; generic WP 208/209.
v2: rejected clause ordering, no proof accepted.
v3: specification-only Eva runs but loses dependency precision.
v4: rejected experiment; an extra payload assertion was accidentally inserted
before the payload-fit check and is not valid there. No v4 result is accepted.
v5: corrected assertion placement and dependency clauses; general WP 241/242,
only payload initialization open. Caller 6/7. Extra hints did not close the goal.
v6: removed the extra hints and split independent callee WP paths. This attempt
hit its 240-second wall-clock limit after scheduling 2851 goals and produced no
complete report. It is not accepted. The final generator uses the completed v5
contract and annotations (checked for exact text identity). Caller still 6/7.

The new contract is a generated candidate, not marked human-reviewed. Do not
promote partial results or this caller's finite context to universal acceptance.
