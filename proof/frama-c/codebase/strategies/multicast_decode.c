/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Built-in checked finite-domain case splits. No extra axioms or assumptions.
 * Each split also checks the two out-of-range branches against the C type.
 */
/*@ \wp::strategy DecodeSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy DecodeByte:
      \tactic("Wp.range", \incontext((x >> 4)), \select(x),
         \param("inf",0), \param("sup",255), \children(DecodeSMT)), DecodeSMT;
    \wp::strategy DecodeWord:
      \tactic("Wp.range", \incontext((x >> 12)), \select(x),
         \param("inf",0), \param("sup",65535), \children(DecodeSMT)), DecodeSMT;
*/
