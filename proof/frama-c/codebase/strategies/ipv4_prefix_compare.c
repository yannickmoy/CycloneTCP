/* Built-in checked mask-to-modulo rewrites, scoped to the exact full-prefix goal. */
/*@ \wp::strategy PrefixCompareModOne:
      \tactic("Wp.modmask", \ingoal(x: (_ & 4294967295)), \select(x), \children(Memory)), Memory;
    \wp::strategy PrefixCompareMods:
      \tactic("Wp.modmask", \ingoal(x: (_ & 4294967295)), \select(x), \children(PrefixCompareModOne)), PrefixCompareModOne;
*/

/*@ \wp::proof PrefixCompareMods: prefix_full_exact; */
