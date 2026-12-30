# Full WP audit at five seconds

These runs select all goals in `parse` and `reproduce`, with RTE and initialization checks. They do not prove every obligation. WP reports its usual unsupported alignment/function-pointer guard warnings in the logs.

## indirect: 60/70

Unproved goals (all timed out):

- `bytes_parse_ensures`
- `bytes_parse_ensures_2`
- `bytes_parse_ensures_3`
- `bytes_parse_assert_rte_initialization_5`
- `bytes_reproduce_assert_rte_initialization`
- `bytes_reproduce_assert_rte_pointer_value`
- `bytes_reproduce_assert_copied`
- `bytes_reproduce_assert_rte_mem_access`
- `bytes_reproduce_call_memcpy_requires_valid_dest`
- `bytes_reproduce_call_memcpy_requires_separation`

## control: 62/70

Unproved goals (all timed out):

- `bytes_parse_ensures`
- `bytes_parse_ensures_2`
- `bytes_parse_ensures_3`
- `bytes_reproduce_assert_rte_initialization`
- `bytes_reproduce_assert_rte_pointer_value`
- `bytes_reproduce_assert_rte_mem_access`
- `bytes_reproduce_call_memcpy_requires_valid_dest`
- `bytes_reproduce_call_memcpy_requires_separation`

The target copy assertion includes the `memcpy` separation hypothesis even though proving that call precondition is a separate open goal. The focused result isolates a proof-performance problem under those hypotheses; it is not a complete certificate for this program.
