# Union/bitfield workaround search

Checked 2026-12-24 for the aggregate assignment in `mqttSnFormatWillTopic`.
The installed tool is Frama-C 33.0 (Arsenic). No confirmed, source-preserving
WP switch workaround for this exact case was found in the online material reviewed.

## What is documented

- The [WP 31 manual, section 3.8](https://frama-c.com/download/wp-manual-31.0-Gallium.pdf#page=60)
  recommends `Bytes+raw` when an unaliased union would otherwise be represented
  by the Hoare model. This changes variable representation; it does not promise
  support for C bitfields. Its adjacent Region section describes dispatching
  heterogeneous regions to Bytes, so Region is not an independently established
  cure for a Bytes operation that is unsupported.
- A [developer explanation from July 2020](https://www.frama-c.com/html/fc-discuss/2020-July/msg00011.html)
  describes the restrictions behind Typed and heterogeneous accesses. Its
  `Typed+cast` suggestion is explicitly unsound without manual side-condition
  checking. That historical explanation is not evidence that current Bytes is
  unimplemented, nor permission to accept a result after suppressing warnings.
- A [November 2024 answer about type-punning](https://stackoverflow.com/questions/79212808/verifying-a-type-punning-multibyte-optimization)
  identifies missing relationships between differently typed views and bit
  operations. It concerns a related example, not a tested fix for this function.

The generic online WP manual currently identifies itself as version 34. Its
description of `-wp-havoc` concerns aggregate-copy encoding. The installed 33.0
help already reports the newer memcpy encoding as its default (`-wp-no-havoc`);
the recorded failure occurs with that default. It is not a missing option here.

## Local checks and practical avenues

The controlled four-way check is retained under
`out-model-selector-check-20261224-052254/comparison.json`, with the same source,
contracts, configuration and Qed-only settings:

| Model | Diagnostic |
| --- | --- |
| `Bytes` | Six bitfield rejection errors |
| `Bytes+raw` | Same six errors |
| `Typed` | Union soundness warning |
| `Typed+raw` | Same union warning |

Eva uses a different memory abstraction and analyzes the actual union/bitfield
copy. The current contract/context retry consequently keeps plain `Typed` for WP
as requested, and records Eva's independently established runtime checks. Any
remaining WP-dependent representation reasoning still requires review; using Eva
first does not certify every goal generated under an unsuitable WP model.

A possible code-design alternative, not applied or claimed as an online-tested
fix, is explicit byte serialization and masks instead of a packed union/bitfield
overlay. That would require layout/endianness and behavioral validation. Merely
changing a whole-union assignment to an `.all` assignment is not established as
a general sound workaround, because accesses through other views may remain.
