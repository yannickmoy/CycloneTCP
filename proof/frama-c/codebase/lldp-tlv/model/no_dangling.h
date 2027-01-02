/* For WP runs only. libc's non_escaping uses \dangling, which WP 33 turns into false: after any memcmp of one byte or
   more it could then prove anything. This function-like macro replaces the USES of the predicate in the string.h
   contracts by \true (its definition is not followed by a parenthesis, so it stays). The clauses themselves are
   still required: Eva proves them on the unchanged contract. */
#define non_escaping(s, n) \true
