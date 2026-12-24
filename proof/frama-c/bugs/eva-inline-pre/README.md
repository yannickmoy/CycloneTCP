# Eva entry-value assertion after inlining

A parameter equals its entry value at the start of this identity function.
Eva establishes the assertion with the ordinary call, but reports Unknown after
`-inline-calls identity`. Reproduced on Frama-C 33.0 and 34.0. The normalized code
retains `\at(x,Pre)` after making `x` a local in the caller.

This is an Eva/inlining precision investigation, not evidence of an unsound proof.
Independent WP/Qed establishes this tiny assertion in both forms. In a larger
buffer traversal, related imported loop invariants remain unresolved in Eva+WP.

```sh
python3 reproduce.py --out out-33
python3 reproduce.py --frama-c /path/to/frama-c-34 --out out-34
```

No libc model, external prover, network access or installed-file modification is
needed. See [filing draft](ISSUE.md) and the two evidence directories. No issue was
submitted. A practical diagnostic is to retain modular calls while supplying real
callee bodies to Eva; prove the callee separately and track its remaining alarms.
