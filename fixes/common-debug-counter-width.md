# Common debug array counter width — applied

`Common/debug.c:debugDisplayArray` now uses `size_t i` to match its `size_t length`. A uint_t cursor can wrap at UINT_MAX while the size_t loop bound remains larger. Ordinary byte output and stream behavior are unchanged.

The original source, exact patch/hashes, actual zero/17-byte output regressions and declared-counter boundary test are in [dhcp-runtime-boundaries-20261228](dhcp-runtime-boundaries-20261228/README.md). The boundary harness exercises the actual source declaration at UINT_MAX; it does not print billions of lines or establish arbitrary callback ownership. No current Frama-C proof is claimed.
