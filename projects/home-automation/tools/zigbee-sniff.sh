#!/usr/bin/env bash
# Capture and decode Zigbee on the sniffer Pi. Run from Windows Git Bash or Linux.
#   zigbee-sniff.sh capture <label> [seconds=300] [channel=11]   prints CAPTURING once frames arrive
#   zigbee-sniff.sh decode <file.pcap> <display filter> [field ...]
# The network key stays on the Pi.
set -euo pipefail
mode=${1:?capture or decode}; shift
remote() { { printf 'set -- '; printf '%q ' "$@"; echo; cat; } | ssh -o BatchMode=yes sniffer bash -s; }

case $mode in
capture)
    remote "${1:?label}" "${2:-300}" "${3:-11}" <<'PI'
set -eu; umask 077; cd ~/capture
out="$PWD/$(date -u +%Y%m%dT%H%M%SZ)-$1-ch$3.pcap"; log="${out%.pcap}.log"
extcap=$(ls -d .nrf802154-*/nrf802154_sniffer.py | tail -1)
dongle=$(python3 "$extcap" --extcap-interfaces | sed -n 's/.*{value=\([^}]*\)}.*/\1/p' | head -1)
[ -n "$dongle" ] || { echo "No nRF sniffer found. Is another capture running?" >&2; exit 1; }
pipe=$(mktemp -u); mkfifo "$pipe"
tshark -i "$pipe" -a "duration:$2" -F pcap -w "$out" 2>"$log" & writer=$!
python3 "$extcap" --capture --extcap-interface "$dongle" --fifo "$pipe" --channel "$3" --metadata none 2>>"$log" & radio=$!
trap 'kill $radio 2>/dev/null || true; unlink "$pipe"' EXIT
until [ "$(stat -c %s "$out" 2>/dev/null || echo 0)" -gt 500 ]; do
    kill -0 $radio 2>/dev/null && kill -0 $writer 2>/dev/null || { cat "$log" >&2; exit 1; }
    sleep 0.2
done
echo "CAPTURING $out  (stop early: ssh sniffer kill -INT $writer)"
wait $writer || true
capinfos -Mc "$out" | tail -1; sha256sum "$out"
PI
    ;;
decode)
    remote "$@" <<'PI'
set -eu; umask 077; cd ~/capture
file=$1 filter=$2; shift 2
fields=(); for name in "$@"; do fields+=(-e "$name"); done
[ $# -eq 0 ] || fields=(-T fields "${fields[@]}")
export WIRESHARK_CONFIG_DIR=$(mktemp -d)
trap 'unlink "$WIRESHARK_CONFIG_DIR/zigbee_pc_keys"; rmdir "$WIRESHARK_CONFIG_DIR"' EXIT
printf '"%s","Normal","network"\n' "$(sed -n 's/^KEY=//p' .env | tr -cd '0-9a-fA-F:')" >"$WIRESHARK_CONFIG_DIR/zigbee_pc_keys"
tshark -t ad -r "$file" -Y "$filter" "${fields[@]}" 2>/dev/null
PI
    ;;
*) echo "Unknown mode: $mode" >&2; exit 2 ;;
esac
