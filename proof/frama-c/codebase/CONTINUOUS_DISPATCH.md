# Continuous proof investigation

Active authorization: “Restart investigators, and make sure they never stay idle.”
The machine-readable [reservation](continuous-dispatch-20261230.json) and
[lane states](continuous-dispatch-state/) govern the current campaign. The earlier
integration pause is historical and has been superseded.

The [LEANin coordination adapter](../specs/COORDINATION.md) now records completed
deliveries in a durable pending-integration queue. Existing lane files remain the
dispatch authority; the adapter imports observations and handoffs without changing
them. Coordinator turns run `sync`, inspect pending deliveries, perform project
integration, and resync to acknowledge exact registered results. Queue ingestion
alone is not registration, review or proof acceptance.

## Investigator transitions

Keep at least two successor pools prepared. Before activating one, check the
current queue and historical handoffs for duplicate completion or conflicting
ownership. The reserved identities are already authorized; routine activation
does not require another coordinator response.

A completed work unit produces an immutable qualified handoff, then the lane
immediately starts its next eligible reserved pool. A blocker or exhausted
refinement budget produces a documented unresolved outcome, then independent
work continues. Do not repeat an identical failed experiment indefinitely.
Notify the coordinator before the reserve drops below two pools.

Each lane writes only its own state file, including its active pool/phase, next
pools, completed/blocked/skipped targets and progress timestamp. Keep control
state separate from frozen proof inputs. Source snapshots, helper contracts and
shared dependencies retain the current LEANin publication/capture rules.

## Coordinator transitions

At every main progress/status/control turn, inspect the live agents. If a lane
has unexpectedly returned or become idle, immediately restart it with its next
eligible reserved pool. A user status question does not pause the campaign.
Keep disjoint reserves supplied before exhaustion. Integrate and review sealed
results asynchronously while investigators continue; self-review is not proof
acceptance. Shared source/tool changes must respect active capture boundaries.

An explicit later user pause or changed priority supersedes this policy. Genuine
execution/resource blockers must be reported honestly; use independent work
where possible. This protocol supplies continuous work rather than claiming
execution during a stopped session or a service outage.
