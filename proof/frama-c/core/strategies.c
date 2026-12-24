/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Built-in tactics only; no extra axioms or admitted assertions. */
/*@ \wp::strategy CoreSMT: \prover("alt-ergo", "z3", "cvc5", 5);
    \wp::strategy CoreShift:
      \tactic("Wp.shift", \ingoal(x: (_ << _)), \select(x), \children(CoreSMT)), CoreSMT;
*/

/* Normalize the six-bit MAC hash mask before the existing shift strategy.
 * This is a built-in proof transformation, not an additional assumption. */
/*@ \wp::strategy DriverHash:
  \tactic("Wp.modmask", \ingoal(x: (_ & 63)), \select(x), \children(CoreShift)),
  CoreShift;
*/
