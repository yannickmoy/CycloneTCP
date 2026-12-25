/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Built-in WP tactics only: no axioms or admitted goals.
 * Tactic children go directly to SMT, avoiding recursive tactic searches. */
/*@ \wp::strategy SMT: \prover("alt-ergo", "z3", "cvc5", 5);
    \wp::strategy Memory:
      \tactic("Wp.valid", \children(SMT)),
      \tactic("Wp.filter", \children(SMT)),
      SMT;
    \wp::strategy HexBounds:
      \tactic("Wp.modmask", \ingoal(x: (_ & 15)), \select(x), \children(SMT)),
      \tactic("Wp.bitrange", \children(SMT)),
      SMT;
*/

/* Unfold the range predicate with WP's checked definition tactic. */
/*@ \wp::strategy ChecksumRangeSMT: \prover("alt-ergo", "z3", "cvc5", 5);
    \wp::strategy ChecksumRange:
      ChecksumRangeSMT,
      \tactic("Wp.unfold", \when(p: P_netBufferRangeInitializedTail((..))),
         \select(p), \children(ChecksumRangeSMT)),
      \tactic("Wp.unfold", \ingoal(p: P_netBufferRangeInitializedTail((..))),
         \select(p), \children(ChecksumRangeSMT)),
      \tactic("Wp.unfold", \incontext(p: P_netBufferRangeInitializedTail((..))),
         \select(p), \children(ChecksumRangeSMT)),
      Memory;
*/

/* Built-in checked tactic: normalize byte masks before the existing Memory strategy. */
/*@ \wp::strategy PppFcsMask:
  \tactic("Wp.modmask", \ingoal(x: (_ & 255)), \select(x), \children(Memory)),
  Memory;
*/

/*@ \wp::strategy PppFcsChunks: ChecksumRange, PppFcsMask; */
