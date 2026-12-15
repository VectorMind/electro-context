#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == --noninteractive ]]; then
    elevate=(sudo -n /usr/bin/systemctl)
    shift
else
    elevate=(sudo /usr/bin/systemctl)
fi

unit=${1:-}
case "$unit" in
    pc_power.service|bathroom.service|heat_cut.service|watchbots.service|astro.service) ;;
    *) printf 'Choose pc_power.service, bathroom.service, heat_cut.service, watchbots.service, or astro.service.\n' >&2; exit 2 ;;
esac
[[ $# == 1 && $(id -un) == wass && $(hostname -s) == silent ]]

stage=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
destination="$HOME/.config/systemd/user/$unit"
systemctl is-active --quiet "$unit"
[[ $(systemctl is-enabled "$unit") == enabled ]]
[[ $(systemctl --user show -p LoadState --value "$unit") == not-found ]]
[[ ! -e "$destination" && ! -L "$destination" ]]
systemd-analyze --user verify "$stage/units/$unit"

log_file=$(python3 - "$unit" <<'PY'
from datetime import datetime, timezone
import json
from pathlib import Path
import socket
import sys

name = sys.argv[1]
locations = {
    "pc_power.service": "js/pc_control",
    "bathroom.service": "py/bathroom",
    "heat_cut.service": "py/heating",
}
if name in locations:
    directory = Path.home() / "raspi" / locations[name]
    specific = directory / f"config_{socket.gethostname()}.json"
    config = specific if name != "pc_power.service" and specific.is_file() else directory / "config.json"
    template = json.loads(config.read_text())["log"]["logfile"]
    date = (datetime.now(timezone.utc).strftime("%Y-%m-%d") if name == "pc_power.service"
            else datetime.now().strftime("-%Y.%m.%d"))
    filename = Path(template.replace("(date)", date))
    if not filename.is_absolute() or filename.parent != Path.home() / "share":
        sys.exit(f"Review the changed log location before moving {name}: {filename}")
    print(filename)
PY
)
if [[ -n "$log_file" ]]; then
    [[ -w "$(dirname -- "$log_file")" && ! -L "$log_file" ]]
fi

installed=0
moved=0
rollback() {
    status=$?
    if (( status == 0 || ! installed )); then
        return
    fi
    if (( moved )); then
        printf 'Cutover failed. Restoring %s under the system manager.\n' "$unit" >&2
        if systemctl --user disable --now "$unit" && ! systemctl --user is-active --quiet "$unit"; then
            "${elevate[@]}" enable --now "$unit" || printf 'System unit restore failed. Start %s as administrator.\n' "$unit" >&2
        else
            printf 'Stop the user unit before restoring the system unit.\n' >&2
            return
        fi
    fi
    if cmp -s "$stage/units/$unit" "$destination"; then
        rm -- "$destination"
        systemctl --user daemon-reload
    fi
}
trap rollback EXIT

install -d "$(dirname -- "$destination")"
install -m 0644 "$stage/units/$unit" "$destination"
installed=1
systemctl --user daemon-reload
if ! "${elevate[@]}" disable --now "$unit"; then
    if ! systemctl is-active --quiet "$unit" || [[ $(systemctl is-enabled "$unit") != enabled ]]; then
        moved=1
    fi
    exit 1
fi
moved=1
if systemctl is-active --quiet "$unit"; then
    exit 1
fi

if [[ -n "$log_file" && -e "$log_file" && ! -w "$log_file" ]]; then
    archive=$(mktemp -d "$HOME/share/.before-user-unit.XXXXXX")
    mv -- "$log_file" "$archive/"
    printf 'Previous log saved in %s\n' "$archive"
fi

systemctl --user enable --now "$unit"
for (( attempt=0; attempt<12; attempt++ )); do
    pid=$(systemctl --user show -p MainPID --value "$unit")
    if systemctl --user is-active --quiet "$unit" && [[ $(ps -o user= -p "$pid" | xargs) == wass ]]; then
        if [[ "$unit" == astro.service ]]; then
            if curl -fsS --max-time 2 -o /dev/null http://localhost:4000/; then
                break
            fi
        elif ss -Htnp | awk -v owner="pid=$pid," '$5 ~ /:1883$/ && index($0,owner) { found=1 } END { exit !found }'; then
            break
        fi
    fi
    sleep 2
done
(( attempt < 12 ))
systemctl --user show "$unit" -p ActiveState -p MainPID -p UnitFileState
printf '%s is running under the wass user manager.\n' "$unit"
