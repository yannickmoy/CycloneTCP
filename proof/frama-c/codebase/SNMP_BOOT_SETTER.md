# SNMP engine-boot setter

Follow-up to [SNMP_BOOT_GETTER.md](SNMP_BOOT_GETTER.md). [Evidence index](snmp-boot-setter-results.json), [annotation/interface/driver patch](snmp-boot-setter-annotations.patch).

`snmpAgentSetEngineBoots` has **57/57 independent actual-body WP goals under WP's additional allocation-separation hypothesis**. The modular attempt remains **50/51**: initialization of the stored clock result is unresolved. The actual-body context has **20 Valid target properties** and eight original caller requirements Valid. A separate `-wp-check-memory-model` pass makes the additional separation explicit and validates it at all four context call sites: **12/12 caller requirements Valid**, including the four separation checks. This closes the constructed context; it does not establish the extra hypothesis for arbitrary caller heaps.

The contract retains all signed int32 boot counts and all uint32 tick values. Null context returns invalid-parameter; a negative count with non-null context returns out-of-range without dereferencing the context, including a one-past context pointer. Successful calls require writable context storage and initialized tick storage, set the boot count, reset engine time to zero, and initialize the stored system time. Only those three fields are written. No initialized context or mutex payload is required. Both untouched-payload and untouched-mutex assertions are Valid.

The selected backend is the pinned no-RTOS implementation with host-OS clock branches disabled and the default identity tick conversion. Its two mutex frame goals and the clock's two goals, including its initialization check, all pass independently. From validates all four setter dependencies and the clock's return dependency. The model's extra condition is `\separated(context + (..), &systemTicks)`. It is recorded as a proof-model condition, rather than silently narrowing the public null/negative-count cases. Asynchronous ticks, physical clock accuracy, concurrency, alternative conversions and other clock backends are outside this result.

The detailed setter contract is enabled by `FRAMAC_SNMP_BOOT_CLOCK`, defined only by the explicit [clock proof interface](../models/snmp_boot_clock.h) for the selected backend. Other active clock backends retain an unresolved weak contract; the SNMPv3-disabled constant-return branch has a separate **2/2** control with its no-RTE exception stated. An intermediate parse failure came from an empty annotation when the proof interface was absent; the explicit unresolved fallback fixes that without changing the selected theorem or executable code.

[verify_boot_setter_body.py](verify_boot_setter_body.py) checks the original modular inputs and clock call requirement, reproves all three actual dependencies, then omits only the proved clock interface contract from a temporary header view. It inlines the unchanged clock body and proves the full, unchanged setter contract. The view has identical C tokens and native preprocessing with the original/view headers both explicitly included. No statement contract is skipped. It separately checks the generated model requirements in Eva and freezes sources, models and configurations before and after. The generated-WP phase used to expose model requirements is a diagnostic, not another completed proof schedule.

Generic unsupported WP alignment/function-pointer guard classes remain excluded. All 29 proof-policy tests pass. No production C or library axiom changed. The setter is not registered as unconditionally proved: the modular initialization gap and the additional model condition remain visible in the queue.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-boot-setter-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-boot-setter-targets.json \
  --out proof/frama-c/codebase/out-snmp-boot-setter-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_boot_setter_body.py \
  --modular-run proof/frama-c/codebase/out-snmp-boot-setter-replay \
  --out proof/frama-c/codebase/out-snmp-boot-setter-body-replay
```

Exact commands, parsed bodies, dependency/interface checks, model requirements, input hashes, diagnostics and tool versions are indexed above. Historical results remain bound to their own snapshots.
