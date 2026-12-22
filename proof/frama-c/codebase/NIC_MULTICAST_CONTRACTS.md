# NIC and multicast contract refinement

The later [recursive parent-chain follow-up](NIC_PARENT_PREDICATE.md) completes
the accessor proof. The results below describe the preceding source snapshot.

The contracts now include `ensures \initialized(\result);` and
`ensures \valid(\result);` for `nicGetPhysicalInterface`. Executable production C
is unchanged. The initialized-data postcondition is Valid in the constructed Eva
context; the full function proof remains incomplete. No new complete proof is
added to the cumulative totals.

## Contracts and scope

The accessor only selects an existing interface. Its new preconditions require
an initialized initial interface and, when parent traversal is enabled, a valid,
initialized interface pool. The initial interface and every traversed non-null
parent must belong to that pool. Cycles are allowed: the existing loop is bounded
by `numInterfaces`. Loop invariants, a decreasing variant and intermediate
initialization assertions support these obligations. The return dependency is
explicit and no caller memory is modified.

`\initialized(\result)` concerns the pointed-to `NetInterface` object, including
its representation/padding in this model. It does not recursively initialize
objects reached through its pointer fields or establish that every initialized
pointer is non-dangling. This is a stronger caller requirement than initializing
only the fields the accessor reads.

`ethDropMacAddr` now requires readable initialized MAC bytes, a valid interface,
initialized reference counts and initialized addresses in occupied filter slots.
The no-driver behavior has an explicit filter-table write frame, dependencies,
return values and loop frame. The hardware-driver behavior deliberately has no
bounded write guarantee: `nicUpdateMacAddrFilter` invokes device callbacks whose
contracts are still needed. The helper has a precise no-driver contract too.
No arbitrary callback is modeled as read-only or as writing only the interface.

`ipv4DropMulticastAddr` propagates the accessor requirements and requires a
multicast group address. `ipv4MapMulticastAddrToMac` guarantees initialized output
bytes when given a non-null output and a multicast address. A trial requirement
using `&ipAddr` was removed: taking the address of this scalar formal in a
precondition caused WP to fail when substituting a scalar actual at the call.

Field-dependent contracts reside on definitions because the public headers are
included before the full network types are available. The accessor header also
contains its type-independent validity/initialization clauses. Use
`--contract-interfaces` to import the complete definition contracts at modular
call sites; the header subset alone is not the complete proof specification.

## Verification

Frama-C 33.0, x86_64, feature-enabled profiles, the local string model without
`non_escaping`, and Alt-Ergo/Z3/CVC5 were used. Eva precedes WP. The accessor and
mapping helper use `Bytes`; multicast removal, Ethernet removal and the driver
helper use `Bytes+raw`. The latter passes the earlier Region string-model error.

The initial Bytes+raw attempt, before these contract refinements, closed 4/5
independent goals. Eva+WP marked its five target properties Valid, but missing
callee effects/dependencies prevented acceptance. Separate Z3 and CVC5 runs also
left the same initialization goal unresolved. The historical record is
[retained here](ipv4-drop-bytes-raw-results.json); it does not certify the refined
source.

The latest run is `out-ipv4-drop-callee-contracts-final`:

- `nicGetPhysicalInterface`: independent WP reaches the wall limit. Combined WP
  closes 20/22 goals. Both returned-object validity and initialization are Valid
  in Eva and the combined property report. Two pointer-value goals time out;
  the combined report has 36 Valid, six Partially proven and two Unknown target
  properties. Parent-pool membership, frames and termination are therefore not
  all established. Two quantified wrapper preconditions are Unknown, reported
  separately from target obligations.
- `ethDropMacAddr`: Eva has 30 Valid target properties in the no-driver context;
  independent and combined WP hit their wall limits. This is not a proof of the
  hardware-driver behavior.
- `nicUpdateMacAddrFilter`: unknown callback targets and missing `calls` contracts
  remain blockers. Eva's no-driver context has six Valid and 26 Dead properties;
  the dead driver branch is not counted as verified.
- `ipv4DropMulticastAddr`: independent WP times out. Eva has 23 Valid and two
  Unknown target properties. Combined WP also reaches its limit, with an open
  effect-frame warning. No completed proof is claimed.

The constructed contexts initialize three interface objects and their padding,
allow null/in-pool parents including cycles, and choose an arbitrary starting
interface. Only the accessor context allows a non-null driver descriptor; it
never calls its callbacks. Other contexts exercise the real NIC/Ethernet bodies
with null drivers, one fixed multicast address, matching/nonmatching slots and
reference counts from zero through three. Larger pools, other storage layouts,
all addresses and hardware callbacks remain outside this coverage. Whole-object
initialization in an automatically generated context had made the earlier call
unreachable; those dead results were rejected.

- `ipv4MapMulticastAddrToMac`: independent WP closes 34/36 goals; combined WP
  closes 14/15. The added initialized-output postcondition remains Unknown
  (25 other combined target properties are Valid). Earlier proofs of a weaker
  contract do not certify this new guarantee.

The source-bound [result record](nic-multicast-contracts-results.json) includes
all five attempted functions, exact statuses, source hashes and integrity checks.
The native executable-baseline and runner input-integrity checks passed; the
proof-policy and contract-interface tests passed (18 tests, seven subtests).
`\from` clauses were reviewed against the bodies, not independently certified
by WP. These stronger contracts must also be checked at other callers before
using them to claim codebase-wide safety.

## Replay and GUI

From the CycloneTCP root, with a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-drop-callee-contracts-selection.json \
  --out proof/frama-c/codebase/out-nic-multicast-replay \
  --jobs 3 --wall-timeout 90 --timeout 3 --eva-timeout 60 \
  --context-wp-timeout 60 --contract-interfaces --context-after-proved
```

Open the recorded accessor attempt with Eva's state followed by WP:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-drop-callee-contracts-final/core__nic.c/nicGetPhysicalInterface/eva/nicGetPhysicalInterface/combined/command.txt
```

For Ethernet removal:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-drop-callee-contracts-final/core__ethernet.c/ethDropMacAddr/eva/ethDropMacAddr/combined/command.txt
```

For IPv4 removal with Bytes+raw:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-drop-callee-contracts-final/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/eva/ipv4DropMulticastAddr/combined/command.txt
```

Use the outer function directory's `command.txt` for independent WP. Regenerate
Eva after source changes; old saved states describe the source at analysis time.
Logs and saved states are ignored temporary artifacts. The contexts, contracts,
selection, configuration, report and source-bound record are reviewable inputs.
