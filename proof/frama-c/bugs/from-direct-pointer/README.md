# Direct pointer dependency validation

From reports Unknown for `assigns \result \from data, data[0];` on a function
returning `data + data[0]`. Repeating `indirect:data` makes the clause Valid.
Both Frama-C 33 and 34 show this discrepancy. A negative control omitting the
direct offset-byte dependency remains Unknown, as expected.

The [official indirect-assigns tutorial](https://frama-c.com/2016/10/12/A-mini-ACSL-tutorial-for-Value-part-3-indirect-assigns.html)
states that direct dependencies include indirect ones. The repetition should be
semantically redundant; it is a validator workaround, not a missing C hypothesis.
See the [local filing draft](ISSUE.md) and versioned evidence. No issue was submitted.

```sh
python3 reproduce.py --out out-33
python3 reproduce.py --frama-c /path/to/frama-c-34 --out out-34
```

The script needs Eva/From only, no local libc replacement or external solver.
In a separate WP control, all four ordinary goals pass even with the missing
offset dependency, showing why frame/RTE checks do not replace From validation.
