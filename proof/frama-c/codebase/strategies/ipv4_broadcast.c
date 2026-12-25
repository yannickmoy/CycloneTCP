/*@ \wp::strategy BroadcastBitSMT: \prover("alt-ergo","z3","cvc5",3); */
/* Checked complement identity for uint32 values. Decompose 33 bits, including
 * the extra zero bit, so both child obligations are validated. No added axioms. */
/*@ \wp::strategy BroadcastBits:
      \tactic("Wp.bitwised", \ingoal(p: ((x | y)==z)), \select(p),
         \param("Wp.bitwised.range",33), \child("range",Memory), \child("bitwise",BroadcastBitSMT)),
      Memory;
*/
/*@ \wp::proof BroadcastBits: broadcast_complement; */
