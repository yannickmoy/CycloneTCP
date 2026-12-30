# WP/Bytes: conditional assigns range on a local struct causes Why3 translation errors

## Summary

The attached `repro.c` initializes a local two-field descriptor, copies bytes
with stock `memcpy`, then asserts equality using the stock logic `memcmp`.
With a conditional array range in the initializer's `assigns` clause, WP fails
to translate the copied-content assertion and a `memcpy` precondition to Why3.
Changing only that frame to `assigns *v;` makes all 16 scheduled goals valid.

Reproduced on installed Frama-C 33.0 (Arsenic) and 34.0 (Selenium), x86_64,
Bytes, with Alt-Ergo 2.4.3, CVC5 1.2.1, and Z3 4.13.3. No Eva, saved state,
project headers, modified library specifications, or user axioms are involved.

## Reproduction

Download `repro.c` alongside this report and run:

```sh
frama-c repro.c -machdep x86_64 -then -wp -wp-model Bytes \
  -wp-fct reproduce,init_view -wp-prover alt-ergo -wp-timeout 5 -wp-print
```

If the installation needs a custom Why3 configuration, add
`-wp-why3-config /path/to/why3.conf`. The accompanying `reproduce.py` also runs
the successful and negative controls and records commands, versions, hashes,
logs, and JSON goal reports.

The relevant write frame is:

```c
requires \valid(v);
requires n > 0;
requires valid_read_or_empty((char *)src, n);
assigns v[0 .. (src != \null ? 0 : -1)];
ensures v->value == src && v->length == n;
```

After the call to that initializer:

```c
memcpy(dst, v.value, v.length);
/*@ assert copied:
    memcmp{Here,Here}(dst, (char *)v.value, v.length) == 0; */
```

## Observed result

Both versions report 16 scheduled goals, with 14 valid. The two remaining goals
are `bytes_reproduce_assert_copied` and
`bytes_reproduce_call_memcpy_requires_separation`.

Frama-C 33.0 reports, for each selected prover:

```text
[Why3 Error] anomaly: Not_found
```

Frama-C 34.0 reports:

```text
[Why3 Error] Type mismatch between 'a -> 'b and wp.generated.
             __anonstruct_View_1.__anonstruct_View_1
```

These are failed translations, not five-second timeouts. The process returns
zero despite these goal failures; the JSON reports and complete logs retain
the failures. The initializer's own obligations are valid in the same run.

In the 34.0 printed assertion goal, a call-effect hypothesis contains:

```text
Have: ((a_1 = null) -> (v_1[0] = v[0])).
```

Here `v` is also used as a structure, for example through `v.value`. This may
indicate an array/structure mismatch in the representation of conditional call
effects. That is a diagnostic hypothesis, not a confirmed internal cause.

## Expected result and controls

WP should export a well-typed Why3 goal for the conditional frame. Its caller
obligations should be equivalent to those from `assigns *v;`: the requirements
make `src` non-null, so the conditional frame designates exactly one `View`.

With `-cpp-extra-args=-DDIRECT_FRAME` before `-then`, all 16 scheduled goals prove
on both versions. With that option plus `-DNEGATIVE_CONTROL`, the assertion is
changed to `memcmp != 0`; it remains unproved as expected, and all other goals
prove without a Why3 translation error. The native C code is identical in all
three cases; only annotations change.

This is a translation/automation report, not evidence of an unsafe `memcpy`
implementation or an unsound successful proof. The example was derived while
investigating a larger timeout, but that timeout's cause is not established by
this reduction. No upstream issue has been filed by this investigation.
