#!/bin/sh
# Usage: run_regression.sh CYCLONETCP_ROOT OUT_DIR   (Common and CycloneCRYPTO must sit next to the root)
# Runs each scenario with ASan/UBSan and compares the output with what the repaired source gives.
root=$(cd "$1" && pwd); out=$2; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$out"; out=$(cd "$out" && pwd); cd "$root" || exit 2
export ASAN_OPTIONS=detect_leaks=0; status=0
build() { # NAME SOURCES... ; flags in $D
  bn=$1; shift
  gcc -std=gnu11 $STD -g -O0 -w -fsanitize=address,undefined -fno-sanitize-recover=all -U__linux__ -U__FreeBSD__ -I. -I../Common -Icore -Iproof/frama-c/codebase/config -Iproof/frama-c/config -Iconfig -I../CycloneCRYPTO -I../CycloneCRYPTO/config -I../CycloneSSL -I../CycloneSSL/config -include ../Common/error.h -include strings.h $D \
    -ffunction-sections -Wl,--gc-sections -Wl,--unresolved-symbols=ignore-all -no-pie -Wl,-z,muldefs -o "$out/$bn" "$@" ../Common/cpu_endian.c 2> "$out/$bn.build" || { echo "BUILD FAILED $bn"; head -5 "$out/$bn.build"; exit 2; }
}
check() { # LABEL EXPECTED BINARY ARGS...
  l=$1; e=$2; b=$3; shift 3; r=$("$out/$b" "$@" 2>&1)
  if printf '%s' "$r" | grep -qF -- "$e" && ! printf '%s' "$r" | grep -q 'ERROR: AddressSanitizer\|runtime error'; then echo "pass $l"; else echo "FAIL $l: $(printf '%s' "$r" | grep -v '^$\|^=*$' | head -1 | cut -c1-120)"; status=1; fi
}
STD=-std=c11; D=; build bsd "$here/bsd_socket_test.c" core/bsd_socket.c core/bsd_socket_misc.c; STD=
check "sendmsg, short IPv6 packet information" "sendmsg -> 1" bsd 1
check "sendmsg, two control messages" "tos 11 (11 expected), ttl 22" bsd 2
check "getaddrinfo without a service" "getaddrinfo -> 0, port 0" bsd 3
check "select, long timeout" "waited 3000000000 ms" bsd 4
check "getnameinfo, port 80" "port 80 (80" bsd 5
D="-DWEB_SOCKET_SUPPORT=1"; build ws "$here/web_socket_close_test.c" web_socket/web_socket_frame.c web_socket/web_socket.c web_socket/web_socket_misc.c ../Common/str.c
check "WebSocket close frame of 4000 bytes" "call 3" ws
for a in Login:4:381:382 Plain:1:123:124 CramMd5:3:348:349; do IFS=: read -r n last ok bad <<X
$a
X
  sed "s/AUTHNAME,/\"$n\",/" "$here/smtp_auth_test.c" > "$out/smtp_$n.c"; D="-DSMTP_CLIENT_SUPPORT=1 -DSMTP_CLIENT_CRAM_MD5_AUTH_SUPPORT=1 -DAUTH=smtpClient${n}Auth -DLAST=$last"; build "smtp_$n" "$out/smtp_$n.c" smtp/smtp_client_auth.c ../CycloneCRYPTO/encoding/base64.c ../Common/str.c
  check "SMTP $n, $ok characters accepted" "last command 5" "smtp_$n" $ok
  check "SMTP $n, $bad characters refused" "error 236" "smtp_$n" $bad
done
D="-DSNMP_AGENT_SUPPORT=1 -DSNMP_DES_SUPPORT=0"; build snmp "$here/snmp_counter_test.c" snmp/snmp_agent_object.c snmp/snmp_agent_message.c ../CycloneCRYPTO/encoding/oid.c
check "SNMP counter with 4 bytes left" "buffer: EE" snmp
D="-DPPP_SUPPORT=1"; build ppp "$here/ppp_configure_reply_test.c" ppp/ppp_misc.c ppp/ppp.c ppp/lcp.c ppp/ppp_debug.c core/net_mem.c core/net_misc.c
check "PPP Configure-Nak, request of 1376 bytes" "result 0" ppp 1376
check "PPP Configure-Nak, request of 1400 bytes" "result 236" ppp 1400
exit $status
