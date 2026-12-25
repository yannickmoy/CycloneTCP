/* Checked shift rewriting and complete exponent split, retaining both outer branches.
 * The range1..12 leaves shift zero in the lower branch; no branch is discarded. */
/*@ \wp::strategy WebSocketUtf8Child: SMT, CoreShift;
 \wp::strategy WebSocketUtf8: CoreShift,
 \tactic("Wp.range", \ingoal((x << n)), \select(n), \param("inf",1), \param("sup",12), \children(WebSocketUtf8Child)), CoreShift;
*/
