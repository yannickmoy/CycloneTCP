#!/bin/sh
# Usage: run_regression.sh CYCLONETCP_ROOT OUT_DIR   (Common must sit next to the root)
# Builds both tests with ASan/UBSan against the C in the given tree.
set -e
root=$(cd "$1" && pwd); out=$2; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$out"
inc="-I$root -I$root/../Common -I$root/proof/frama-c/core/config -I$root/proof/frama-c/config -include $root/../Common/error.h -DLLDP_SUPPORT=ENABLED -U__linux__"
cc="gcc -g -w -fsanitize=address,undefined -fno-sanitize-recover=all $inc"
$cc "$here/length_check_test.c" "$root/lldp/lldp_tlv.c" -o "$out/length"
# an LLDPDU of up to 1500 bytes: a 600-byte string fits the unit but not the 9-bit length field
$cc -DLLDP_MAX_LLDPDU_SIZE=1500 "$here/length_check_test.c" "$root/lldp/lldp_tlv.c" -o "$out/large"
$cc "$here/dll_ext_bits_test.c" "$root/lldp/lldp_ext_dot3.c" "$root/lldp/lldp_tlv.c" "$root/../Common/cpu_endian.c" -o "$out/bits"
status=0
for t in "length w" "length o" "large n" bits; do
  echo "== $t"; "$out"/$t 2>&1 | head -4 || true; "$out"/$t >/dev/null 2>&1 || { echo "FAILS"; status=1; }
done
exit $status
