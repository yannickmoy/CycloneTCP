# DHCPv6 IA_NA / IA_ADDR parsers — unreviewed investigation

Both targets remain unresolved. `reviewed=false`, `accepted=false`, `certified=false`. No prior helper certificate was transferred.

Fixed fresh schedule: 13/30 nonempty successful WP exports, 9/9 completed Eva attempts; 94 actual commands. Incomplete/failed/empty exports remain nonpositive. First policy31 and feature15 tests passed.

## Independent source-bound results

- `dhcpv6ClientParseIaNaOption-original`: no successful exported schedule. Model/callee qualifications remain attached.
- `dhcpv6ClientParseIaAddrOption-original`: 15/28. Model/callee qualifications remain attached.
- `dhcpv6ClientParseIaNaOption-scoped`: no successful exported schedule. Model/callee qualifications remain attached.
- `dhcpv6ClientParseIaAddrOption-scoped`: no successful exported schedule. Model/callee qualifications remain attached.

## Domain and remaining obligations

IA_NA caches context.interface before its short-length check. Guarded entry requirements retain short options without pointed-interface validity, wrong IAID with sparse timer/trailing storage, and T1>T2 errors only when T2>0. IA_ADDR retains NULL-context short and invalid-lifetime errors and does not require unused address bytes. Fixed little-endian arithmetic expresses byte swapping; actual endian helper obligations remain separate.

The general branches intentionally retain incomplete storage/helper/write domains. Admitted NULL-context, trailing-extent and readonly-output witnesses are unsafe candidate-domain holes, not rejected-precondition successes. General aliases, cached-versus-reread fields, helper frames and source preservation remain open. No wholesale initialization, separation, clock equality or successful backend premise was inserted.

Only early-error result/frame/termination behaviors are specified. The IA_NA loop annotations are obligations, not assumed facts. Status getter/Add/Remove/NIC/IPv6 declarations and bodies retain their original contracts, including mismatches and model warnings. Modular, combined and independent schedules are distinct; Dead or non-entry fixture properties are not caller coverage.

## Native and controls

{
  "original": {
    "observed": {
      "na_entries": 65672,
      "addr_entries": 192,
      "checks": 197171
    },
    "cursor_observations": [
      {
        "skip": 0,
        "calls": 1,
        "offsets": [
          16
        ]
      },
      {
        "skip": 4,
        "calls": 1,
        "offsets": [
          20
        ]
      },
      {
        "skip": 28,
        "calls": 2,
        "offsets": [
          44,
          44
        ]
      },
      {
        "skip": 32,
        "calls": 2,
        "offsets": [
          48,
          48
        ]
      },
      {
        "skip": 100,
        "calls": 4,
        "offsets": [
          116,
          116,
          116,
          116
        ]
      }
    ],
    "symbols": {
      "dhcpv6ClientParseIaNaOption": true,
      "dhcpv6ClientParseIaAddrOption": true,
      "dhcpv6ClientParseAdvertise": true,
      "dhcpv6ClientAddAddr": true,
      "dhcpv6ClientRemoveAddr": true,
      "ipv6RemoveAddr": true,
      "proofObserveNa": true,
      "proofObserveAddr": true
    },
    "log_sha256": "3cd491bf276cc7b51cafc7e751143fc6b290c26b1fc51f57cf37478a65b36ebc",
    "nm_sha256": "100c9ddea3dbbf9363210b7bc6b92fb3b669b8a27eb398b0bf442b42bffe2cea",
    "ldd_sha256": "340bff86122698d54c8b686b83e57fbebd08d5b53ff521a1771a6b57bdfc02bf",
    "classification": "Finite actual IA target/error/Add/Remove/Advertise paths and byte frames. Sparse/readonly errors separate; general aliases, callback/backend/helper closure not proved."
  },
  "scoped": {
    "observed": {
      "na_entries": 65672,
      "addr_entries": 192,
      "checks": 197171
    },
    "cursor_observations": [
      {
        "skip": 0,
        "calls": 1,
        "offsets": [
          16
        ]
      },
      {
        "skip": 4,
        "calls": 1,
        "offsets": [
          20
        ]
      },
      {
        "skip": 28,
        "calls": 2,
        "offsets": [
          44,
          44
        ]
      },
      {
        "skip": 32,
        "calls": 2,
        "offsets": [
          48,
          48
        ]
      },
      {
        "skip": 100,
        "calls": 4,
        "offsets": [
          116,
          116,
          116,
          116
        ]
      }
    ],
    "symbols": {
      "dhcpv6ClientParseIaNaOption": true,
      "dhcpv6ClientParseIaAddrOption": true,
      "dhcpv6ClientParseAdvertise": true,
      "dhcpv6ClientAddAddr": true,
      "dhcpv6ClientRemoveAddr": true,
      "ipv6RemoveAddr": true,
      "proofObserveNa": true,
      "proofObserveAddr": true
    },
    "log_sha256": "3cd491bf276cc7b51cafc7e751143fc6b290c26b1fc51f57cf37478a65b36ebc",
    "nm_sha256": "100c9ddea3dbbf9363210b7bc6b92fb3b669b8a27eb398b0bf442b42bffe2cea",
    "ldd_sha256": "aefd031918c5e71341a0e5b4e5368f06a211aede41a6ccca20b88a7bf172d91d",
    "classification": "Finite actual IA target/error/Add/Remove/Advertise paths and byte frames. Sparse/readonly errors separate; general aliases, callback/backend/helper closure not proved."
  }
}

Finite actual-body observations are not universal proofs. Both variants use real libc/getter/endian/address helpers; only target-entry counters are inserted. Ordinary Advertise is a finite no-callback caller; Reply is source-only here. Multicast backends abort if reached. Native first-fault source, width and region attribution is retained in validation; no omitted width is invented.

## Findings and provenance

{
  "confirmed_private_repair": {
    "directory": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/fixes/dhcpv6-ia-na-cursor",
    "patch": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/fixes/dhcpv6-ia-na-cursor/implementation.patch",
    "patch_sha256": "b01a2d89cfac94cd02e40c172abe74cf91fd082a283b90cc9f3010ee8cc7c9c1",
    "source_original_sha256": "93cbd79f8ef923683813651d67bbf073ebccbadde0a9ed0336f8c54ff45e5be2",
    "source_repaired_sha256": "70dbc3f737596efe103d2f35e6b1da054a5eeda62541ee101985bda74c2d4789",
    "audit": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/audit-01/summary.json",
    "audit_sha256": "07415c494d0b1479576579f9be9cf0d4e9bd1defbac947bdb7c48737a513e056",
    "status": "Native-tested private fix; shared integration pending; no proof certificate",
    "valid_input_qualification": "Complete allocated packet and initialized context/interface; unknown-option payload is misinterpreted. Arbitrary callbacks/general aliases and external reachability are not claimed."
  },
  "admitted_contract_holes": [
    "NULLcontext forwarded by accepted IA_ADDR branch",
    "NA declared trailing extent exceeds storage",
    "readonly NA timer output after passing entry requirements"
  ],
  "excluded_input_controls": [
    "NULLNAcontext",
    "NULLADDRoption",
    "NULLNAinterface after matching-length guard",
    "shortoptionlengthfield",
    "shortvalidLifetimeword"
  ],
  "source_only_next_findings": {
    "reply_t2": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/findings/dhcpv6-reply-t2-default/source-note.json",
    "qualification": "Source-only arithmetic concern, no actual Reply test or repair in this package"
  },
  "historical_fixes": "Snapshot includes repaired option-add/count and logging/index findings; historical proofs do not certify new executable sources."
}

{
  "formal": "13 complete nonempty exports,12 wall timeouts,5 Undefined array-size translation errors; no refinements or retries. All9Eva commands exit0 does not imply alarm-free or caller closure.",
  "independent": "OriginalIA_ADDR15/28; originalIA_NA and both scoped targets timeout; helper results remain separate model/contract-relative diagnostics. NIC61/61 does not erase union/declaration warnings.",
  "controls": "Named false-effect0/24; missing-requirement batch fails translation before export. Five excluded and three admitted sanitizer controls plus2functionalfalseoracles are finite source-bound outcomes, not minimality or consistency proofs.",
  "native": "Both original/scoped197171checks,65672NA192Addr entries, source-derived predictions matched. Native actual byte-array fixtures use measuredGCCpackedprofile and do not establish portable alias safety. Separate allocated-packet repair witness avoids a declaredcharacterarray premise.",
  "captures": "All4setup/identity/proof/native inner+SDK closures stable751/32376. Baseline has no SDK fingerprint. Wrapper historical no_retroactive_primary_or_parse_capture schema is retained although every separate phase here was captured from start. Not whole-host/Python/dynamiclibrary freeze.",
  "native_controls": "Candidate-only negatives; both-view positive observations. Short2-byte read starts2/reportedinvalid3 of3; validword4-byte read starts24/reportedinvalid27 of27; tailgetter2-byte read at18 after16. NULLUB and readonlySEGV emit no inventedwidth.",
  "provenance": "Metadata-only preparation failure and ineffective first next-pair dedup wording preserved; corrected before actual next-task activation. No proof input/model/executable mutation during captures. Every final reader mapped and recorded before invocation.",
  "refinements": 0,
  "reviewed": false,
  "accepted": false,
  "certified": false,
  "postprocessing_test_capture_correction": {
    "incorrect_historical_text": "Maintained proof policy/config JSON/YAML/TOML/CONF; enclosing recorded capture also hashes source/test C/H/PY/PATCH and installed models.",
    "correction": "The recorded test/audit wrapper captures source/test C/H/PY/PATCH, task files and maintained policy/config inputs. It does NOT directly hash installed share models during tests. No proof/native execution occurred in this phase; the four substantive phase SDK/model closures remain intact. Historical audit status text is retained and superseded here. No retroactive test-model freeze is claimed.",
    "tests_not_repeated": true,
    "audit_status_sha256": "575c61b8b8051ae62eee963f187c2b03aa9c2a20d78be9536aab61493a113a10"
  }
}

The diagnostic baseline has no SDK fingerprint. Every separate setup/identity/proof/native phase captures all 751 installed share files and 32,376 SDK/toolchain files, with exact inputs and actual commands; this is not a whole-host/Python/dynamic-library freeze. Original source and annotation-only views are independently bound by byte/token and preprocessing audits.

Replay: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-client/REPLAY.md`. The explicit-path validator reads fresh outputs and allows solver verdict variance while checking successful goal identities. Raw outputs and prior seals are immutable.
