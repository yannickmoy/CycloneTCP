#!/bin/sh
# Native ASan/UBSan regression of the real core/bsd_socket_misc.c (run from CycloneTCP).
# -std=c11 keeps the host <sys/select.h> away from the project's own fd_set.
set -e
out=$(mktemp -d)
gcc -std=c11 -O1 -g -w -U__linux__ -U__FreeBSD__ -I../Common -I. \
  -Iproof/frama-c/core/config -Iproof/frama-c/config -include ../Common/error.h -include strings.h \
  -fsanitize=address,undefined -fno-sanitize-recover=all \
  "${1:-core/bsd_socket_misc.c}" proof/frama-c/codebase/bsd-socket-misc/native_test.c -o "$out/test"
"$out/test"
