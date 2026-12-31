"""Compare only the witnessed NtpNtsAeadExtension typedef spelling in parsed contracts.

This also checks both normalized uint8_t declarations are unsigned char.
This does not rewrite an import, type, clause, source file, or analysis input.
It accepts the exact same unique normalized packed declaration on both sides,
and checks its original macro-spelled declaration before comparing text.
"""
import hashlib
import re


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def tokens(text):
    return re.sub(r"\s+", "", re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S))


def witness(reference_c, imported_c, source_header, scalar_c):
    source = tokens(source_header)
    spelling = "typedef__packed_struct{uint16_tfieldType;uint16_tlength;uint16_tnonceLength;uint16_tciphertextLength;uint8_tnonce[];}NtpNtsAeadExtension;"
    assert source.count(spelling) == 1, "Original packed field declaration is missing or changed"
    declarations = []
    tags = []
    for text in [reference_c, imported_c]:
        aliases = re.findall(r"\btypedef\s+struct\s+(__anonstruct_NtpNtsAeadExtension_\d+)\s+NtpNtsAeadExtension\s*;", text)
        assert len(aliases) == 1, "Expected one parsed typedef binding"
        tag = aliases[0]
        assert not re.search(r"\b" + re.escape(tag) + r"\b", source_header), "Generated tag collision in original source"
        decls = re.findall(r"\bstruct\s+" + re.escape(tag) + r"\s*\{[^{}]*\}\s*__attribute__\s*\(\(__packed__\)\)\s*;", text)
        assert len(decls) == 1, "Expected one exact packed composite declaration"
        declaration = tokens(decls[0]).replace(tag, "BOUND_TAG")
        assert declaration == "structBOUND_TAG{uint16_tfieldType;uint16_tlength;uint16_tnonceLength;uint16_tciphertextLength;uint8_tnonce[];}__attribute__((__packed__));", "Changed parsed fields or packing"
        declarations.append(declaration)
        tags.append(tag)
    assert declarations[0] == declarations[1]
    assert len(re.findall(r"\btypedef\s+unsigned\s+char\s+uint8_t\s*;", scalar_c)) == 1, "Changed or missing parsed uint8_t binding"
    return {"alias": "NtpNtsAeadExtension", "scalar_typedef_probe_sha256": sha(scalar_c), "reference_tag": tags[0], "imported_tag": tags[1],
            "declaration": declarations[0], "source_header_sha256": sha(source_header),
            "reference_c_sha256": sha(reference_c), "imported_c_sha256": sha(imported_c)}


def compare(reference, imported, bound):
    assert not re.search(r"\b__anonstruct_", reference), "Unexpected anonymous spelling in reference contract"
    tag = bound["imported_tag"]
    occurrences = list(re.finditer(r"\bstruct\s+" + re.escape(tag) + r"\b", imported))
    assert occurrences, "Expected actual typedef expansion difference"
    projected = re.sub(r"\bstruct\s+" + re.escape(tag) + r"\b", bound["alias"], imported)
    projected = re.sub(r"\bunsigned char const \*", "uint8_t const *", projected)
    assert projected == reference, "Any other contract difference is unsupported"
    return {"witness": bound, "occurrences": len(occurrences),
            "reference_sha256": sha(reference), "imported_sha256": sha(imported),
            "comparison_sha256": sha(projected),
            "scope": "Declaration-bound comparison only; imported clauses and analyzed original bodies are unchanged. Not general typedef unrolling."}


def controls(reference_c, imported_c, header, reference, imported, scalar_c):
    tag = re.search(r"\btypedef\s+struct\s+(__anonstruct_NtpNtsAeadExtension_\d+)\s+NtpNtsAeadExtension\s*;", imported_c)[1]
    declaration = re.search(r"\bstruct\s+" + re.escape(tag) + r"\s*\{[^{}]*\}", imported_c)[0]
    changed = declaration.replace("uint16_t length ;", "uint32_t length ;")
    assert changed != declaration
    cases = {
        "changed_source_field": (reference_c, imported_c, "uint32_t length;".join(header.rsplit("uint16_t length;", 1))),
        "missing_source_alias": (reference_c, imported_c, header.replace("} NtpNtsAeadExtension;", "} DifferentExtension;", 1)),
        "changed_parsed_field": (reference_c, imported_c.replace(declaration, changed, 1), header),
        "missing_parsed_alias": (reference_c, imported_c.replace(" NtpNtsAeadExtension;", " DifferentExtension;", 1), header),
    }
    cases["source_tag_collision"] = (reference_c, imported_c, header + "\nint " + tag + ";\n")
    results = []
    for name, args in cases.items():
        try:
            witness(*args, scalar_c)
        except AssertionError as error:
            results.append({"name": name, "rejected": True, "diagnostic": str(error)})
        else:
            raise AssertionError("Ineffective negative control: " + name)
    for name, changed_scalar in [("changed_scalar", scalar_c.replace("typedef unsigned char uint8_t;", "typedef signed char uint8_t;", 1)), ("missing_scalar", scalar_c.replace("typedef unsigned char uint8_t;", "", 1))]:
        assert changed_scalar != scalar_c
        try:
            witness(reference_c, imported_c, header, changed_scalar)
        except AssertionError as error:
            results.append({"name": name, "rejected": True, "diagnostic": str(error)})
        else:
            raise AssertionError("Ineffective scalar control: " + name)
    bound = witness(reference_c, imported_c, header, scalar_c)
    try:
        compare(reference, imported.replace("length >= 4", "length >= 5", 1), bound)
    except AssertionError as error:
        results.append({"name": "changed_clause", "rejected": True, "diagnostic": str(error)})
    else:
        raise AssertionError("Ineffective changed-clause control")
    return results
