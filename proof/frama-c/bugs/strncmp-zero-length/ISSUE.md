# libc/WP: explicit length case in strncmp_zero resolves a prefix-length timeout

## Description

The bundled `strncmp_zero` axiom permits a disjunction without explicitly
separating the short-string and full-prefix cases:

```acsl
strncmp(s1,s2,n) == 0 <==>
  (strlen(s1) < n && strcmp(s1,s2) == 0
   || \forall integer i; 0 <= i < n ==> s1[i] == s2[i]);
```

For two valid strings, proving that equality of `n` prefix characters implies
`strlen(s1) >= n` when `strlen(s2) >= n` times out in the attached example.
Making the second case explicitly conditional on `strlen(s1) >= n` lets the
same assertion prove quickly with the same options.

This is a proof-automation/specification-improvement report, not a demonstrated
soundness bug. For valid NUL-terminated strings, the added guard is logically
redundant: if the first `n` characters are equal and `strlen(s1) < n`, the NUL
at `strlen(s1)` is also the first NUL in `s2`. Their lengths and complete strings
are then equal, so the first disjunct holds. No counterexample to the original
axiom on this domain is claimed. The patch's suitability over the full domain
of the library logic, including bounded nonterminated buffers, needs review.

## Environment

- Frama-C 33.0 (Arsenic) and official 34.0 (Selenium) Linux binary release.
- Linux x86_64; `-machdep x86_64`; WP Bytes.
- Qed, Alt-Ergo 2.4.3, Z3 4.13.3 and CVC5 1.2.1 configured; three seconds.
- Original bundled `string.h` and companion axioms in the original case.
- No Eva, project sources, generated callers, or application-specific contracts.
- The guarded comparison force-includes an otherwise identical companion header.
- Exact commands, versions, input hashes and prover results are attached.

## Minimal source

```c
#include <string.h>
/*@ requires valid_read_string(s);
    requires valid_read_string(prefix);
    requires 0 <= n <= strlen(prefix);
    assigns \nothing;
*/
void prefix_length(const char *s, const char *prefix, size_t n)
{
   if(strncmp(s, prefix, n) == 0)
   {
      //@ assert matched_prefix_length: strlen(s) >= n;
   }
}
```

Command (provide `-wp-why3-config` if needed):

```sh
frama-c repro.c -machdep x86_64 -wp -wp-model Bytes \
  -wp-fct prefix_length -wp-prop @assert \
  -wp-no-init-const -wp-no-init-summarize-array -wp-literals -wp-pruning \
  -wp-prover qed,alt-ergo,z3,cvc5 -wp-timeout 3 -wp-cache none -wp-par 1
```

## Actual and expected results

Both tested releases leave the one selected assertion unproved (timeout).
The assertion is true under the stated preconditions. Ideally the standard model
would support this common prefix-test implication without application-specific
quantifier-instantiation assertions.

The proposed local change in `__fc_string_axiomatic.h` is:

```diff
-  @         || \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]);
+  @         || (strlen(s1) >= n
+  @             && \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]));
```

With that change, the same selected assertion is Valid with Alt-Ergo on both
releases. The script runs both cases from source with the same limits and no
proof cache. It retains all other axioms, including `wcsncmp_zero`, unchanged.
Would this case split, or a derived length lemma with appropriate domain
conditions, be an appropriate library improvement?

## Separate string-literal control

The original application compared against `"::"`, not a symbolic prefix. The
second function in `repro.c` keeps that simpler literal case. Results on both
releases were:

| Case | Bundled axiom | Guarded axiom |
| --- | --- | --- |
| Symbolic prefix and known length bound | Timeout | Valid |
| Literal `"::"`, `-wp-no-init-const -wp-literals` | Timeout | Timeout |
| Literal `"::"`, `-wp-init-const -wp-literals` | Valid | Valid |

Thus the new guard alone does not resolve the application's original literal
assertion with its previous options. `-wp-literals` advertises exporting literal
contents, but `-wp-no-init-const` prevents this proof. If that precedence is
intentional, documenting it would help; this table does not claim an unsoundness.
The missing-constant-facts issue should not be confused with the symbolic
length-case automation issue above.

## Attachments

- `repro.c`, containing the symbolic case and the literal control.
- `reproduce.py`, creating the isolated header and executing six comparisons.
- `strncmp-zero.diff`, the exact proposed companion-header change.
- `evidence-arsenic/` and `evidence-selenium/`: commands, logs, results and hashes.

The tests select assertions only. The expected missing-RTE-guards warning is not
presented as a complete runtime-safety result. This draft has not been submitted.
