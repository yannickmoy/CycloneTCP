# WP: whole-object initialized predicate on a flexible-array struct crashes with duplicate IsInit definition

## Description

WP aborts with an internal duplicate-definition error when a function contract
requires `\initialized(p)` and the pointed-to struct contains a flexible array
member. The function only reads an ordinary fixed field. Replacing the whole-object
precondition with initialization of that field avoids the crash.

## Versions and environment

- Frama-C 33.0 Arsenic and 34.0 Selenium, Linux x86_64.
- `-machdep x86_64`, WP Typed, RTE/initialization checks enabled, Qed only.
- No Eva, libc model, Why3 configuration, third-party headers or project SDK.
- Exact source hash, commands, output, exit statuses and per-goal JSON are attached.

## Reproducer

```c
struct Packet { unsigned short port; unsigned char data[]; };
/*@ requires \valid_read(&p->port);
    requires \initialized(p);
    assigns \nothing;
*/
unsigned short port(const struct Packet *p) { return p->port; }
```

Run:

```sh
frama-c repro.c -machdep x86_64 -then -wp -wp-model Typed \
  -wp-rte -rte-initialized port -wp-fct port -wp-prover qed
```

## Actual result

Both tested versions exit 4 before completing a goal report:

```text
[wp] Failure: Duplicate definition (Definitions.Symbol:IsInit_S1_Packet)
```

Frama-C 33's backtrace passes through `Wp__Register.step_finally`; both logs are
included. The reduced example reproduces the failure independently of the
packet-processing function where it was first encountered.

## Expected result

The aggregate initialization expression should either be handled, or rejected with
a clear unsupported/ill-defined annotation diagnostic if its meaning for a flexible
member is not supported. An internal symbol-definition crash is unexpected.
This report does not propose a definition of initialization beyond the fixed
prefix or assume that a flexible member has an arbitrary fixed length.

## Workaround and control

Replace the initialization requirement with `\initialized(&p->port)`, leaving
the C body and validity requirement unchanged. On both versions WP exports and
proves three scheduled goals with Qed; the console says 5/5 after additionally
counting automatic terminating/unreachable statuses.

The attachment selects this control using `-cpp-extra-args=-DFIELD_INIT` before
`-then`. For an application, state the fixed fields actually read and express any
payload requirements with its independently justified byte extent. No field or
payload should be assumed initialized merely to avoid this failure.

## Attachments

- `repro.c`: both variants, selected by one preprocessing definition.
- `reproduce.py`: portable two-case runner, optionally selecting another Frama-C.
- `evidence-arsenic/` and `evidence-selenium/`: full output and result metadata.

No upstream submission or duplicate-report determination has been made here.
