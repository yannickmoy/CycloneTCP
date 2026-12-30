# Combined DHCPv6 repair native matrix

This source package tests the five integrated repairs together against a guarded
current CycloneTCP checkout. It is not a formal proof or acceptance decision.
Every target/helper definition is re-extracted from that checkout. Historical
fixtures, include/global layouts, and abort-only backend declarations are retained
with provenance. Four functions receive explicit entry observation calls; removing
those calls reproduces the original body tokens. The native preprocessor compares
complete compiled bodies with separately preprocessed current source bodies.

From any directory, choose fresh evidence directories outside `specs/`:

```sh
python3 -B materialize.py --root /path/CycloneTCP --out /evidence/assets
python3 -B run_v4.py --root /path/CycloneTCP --assets /evidence/assets \
  --out /evidence/native --gcc /path/to/gcc
```

The source guard is `expected-source-hashes.json`. Changes require deliberate
revalidation, not silently replacing hashes. The materializer rewrites historical
configuration include paths to the selected checkout. No historical archive is
needed to execute the package. Runtime sources, normalized/preprocessed outputs,
binaries, captures and logs belong only in the external evidence directory.

The completed 2026-12-30 matrix has two successful portions: native-03 covers
Relay, IA_NA, Advertise/Reply, direct/ProcessMessage two-level cursor witnesses,
and Ethernet DUID; native-04 covers non-Ethernet DUID (VLAN on and off) and Status
logging. Earlier capture/reader failures remain intact. `run_v4.py` combines these
paths for future replays; `--groups` and `--duid-modes` support explicit fresh
continuations. Never rerun or overwrite a completed output directory.

Key scopes:

- Relay actual no-RTOS Init/Start/Stop/restart for 1, 3 and 8 slots, zero enumerated
  interfaces, plus NULL/stopped/read-only cases. Excluded network/TCP/task backends
  abort and supply no successful result. No RTOS/live-network claim.
- IA_NA and Advertise/Reply use the repaired helper together. A 284-byte packet
  contains skipped data at both levels and runs through direct APIs and the actual
  one-chunk ProcessMessage path. The historical ordinary matrices and false
  oracles are retained. Actual free-callback controls still expose lifetime gaps.
- DUID compares finite Ethernet/EUI patterns and actual Init. In non-Ethernet
  units the unused NIC helper is explicitly omitted, with a preprocessed target
  check proving that this selected body has no NIC call. This is not a compiled
  NIC-body comparison or a general feature-profile certificate.
- Status checks 784 exact output/frame cases, empty/nonterminated payloads,
  real `/dev/full`, rejected short lengths and a false oracle. Its whole-TU
  PRIuSIZE strict format error remains a failed boundary. No warning suppression
  or arbitrary logging-callback lifetime guarantee is supplied.

Closed evidence: `/home/moy/framac-proof-evidence/dhcpv6-combined-integration-20261230`.
`validate.py` reads that four-attempt historical layout without rerunning tests.
It is a result checker for this matrix, not a proof certificate checker.
Reviewed/accepted/certified remain false.
