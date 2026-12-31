# Explicit relocation boundary

The validators accept explicit map/formal/native/capture paths; map generators accept a fresh evidence root and derive runner locations from their own files. All current reusable assets exist under main specs.

The initial/final `dependencies.json` files nevertheless preserve two historical absolute predecessor bindings under `/home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/ipv4-utilities`: `arp-change-state-v1/state.acsl.in` (f724a3764b2c50cce680d997c8b29aa6beeee1dc5a5ff66b5ba2692d50c10f68) and `arp-flush-queued-v2/queue.acsl.in` (3551d176097c113d52d411f621a00b71c37aaa942c617b34f994d094cf5b281e). Preparation verifies both bytes; it does not silently rebind them by name.

Therefore this package is replayable at fresh evidence paths in the recorded source layout. Arbitrary checkout relocation requires a separately recorded adapter that binds those exact hashes to the relocated reusable files and includes the changed metadata in a fresh capture. No such adapter or arbitrary-checkout run is claimed here. Do not edit historical metadata or imply its old captures covered a new location. Historical maps necessarily retain exact source/profile/tool argv and are not rewritten.
