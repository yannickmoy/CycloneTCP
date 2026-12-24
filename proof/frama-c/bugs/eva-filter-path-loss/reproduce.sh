#!/bin/sh
set -eu
cd "$(dirname "$0")"
output=${1:-out}
mkdir -p "$output"
frama_c=${FRAMAC:-frama-c}
cc=${CC:-cc}
"$frama_c" -version > "$output/version.txt"
for domains in cvalue cvalue,equality cvalue,gauges cvalue,symbolic-locations; do
  "$frama_c" repro.c -machdep x86_64 -main main -no-lib-entry \
    -eva -eva-precision 4 -eva-domains "$domains" \
    > "$output/$domains.log" 2>&1
  printf '\n%s\n' "$domains"
  grep -E 'Frama_C_show_each_reached:|NON TERMINATING FUNCTION' "$output/$domains.log"
done
"$frama_c" split_entry.c -machdep x86_64 -main main -no-lib-entry \
  -eva -eva-precision 4 -eva-domains cvalue,equality \
  > "$output/split-entry.log" 2>&1
grep -q 'Frama_C_show_each_reached: {1}' "$output/split-entry.log"
"$cc" -std=c11 -O0 -Wall -Wextra -pedantic witness.c -o "$output/witness"
"$output/witness" > "$output/witness.log"
cat "$output/witness.log"
# Fails if this installed Frama-C no longer exhibits the reported contrast.
grep -q 'NON TERMINATING FUNCTION' "$output/cvalue,equality.log"
if grep -q 'Frama_C_show_each_reached:' "$output/cvalue,equality.log"; then exit 1; fi
for domains in cvalue cvalue,gauges cvalue,symbolic-locations; do
  grep -q 'Frama_C_show_each_reached: {1}' "$output/$domains.log"
done
