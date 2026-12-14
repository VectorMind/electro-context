#!/usr/bin/env bash
set -euo pipefail

if (( EUID != 0 )); then
    printf 'Run on Silent with: sudo /usr/bin/bash %q\n' "$0" >&2
    exit 1
fi

if [[ $(hostname -s) != silent ]]; then
    echo 'This setup is for Silent.' >&2
    exit 1
fi

unit=hue.service
service_user=wass
service_home=/home/wass
dropin_dir=/etc/systemd/system/hue.service.d
dropin=$dropin_dir/10-run-as-wass.conf
sudo_rule=/etc/sudoers.d/codex-hue
log_file=$service_home/share/hue-$(date +%Y.%m.%d).log
systemctl=/usr/bin/systemctl
visudo=/usr/sbin/visudo

work=$(mktemp -d)
dropin_added=0
rule_added=0
log_owner=

cleanup() {
    local status=$?
    if (( status != 0 )); then
        set +e
        local rollback_failed=0
        if (( rule_added )); then
            rm -f -- "$sudo_rule" || rollback_failed=1
        fi
        if [[ -n $log_owner ]]; then
            chown --no-dereference "$log_owner" "$log_file" || rollback_failed=1
        fi
        if (( dropin_added )); then
            rm -f -- "$dropin" || rollback_failed=1
            "$systemctl" daemon-reload && "$systemctl" restart "$unit" || rollback_failed=1
        fi
        if (( rollback_failed )); then
            echo 'Automatic rollback did not finish. Check hue.service and the two configuration files.' >&2
        elif (( dropin_added || rule_added )) || [[ -n $log_owner ]]; then
            echo 'Setup failed. Restored the previous Hue configuration.' >&2
        fi
    fi
    rm -f -- "$work/hue.conf" "$work/sudoers"
    rmdir -- "$work"
    return "$status"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

cat > "$work/hue.conf" <<'EOF'
[Service]
User=wass
Group=wass
NoNewPrivileges=yes
EOF
printf '%s\n' 'wass ALL=(root) NOPASSWD: /usr/bin/systemctl restart hue.service' > "$work/sudoers"

hue_runs_as_wass() {
    local pid
    pid=$("$systemctl" show "$unit" -p MainPID --value)
    [[ $pid =~ ^[1-9][0-9]*$ ]] &&
        [[ $(ps -o euid= -p "$pid" | tr -d '[:space:]') == "$(id -u "$service_user")" ]]
}

if [[ -e $dropin || -L $dropin || -e $sudo_rule || -L $sudo_rule ]]; then
    if cmp -s -- "$work/hue.conf" "$dropin" && cmp -s -- "$work/sudoers" "$sudo_rule" &&
        "$systemctl" is-active --quiet "$unit" && hue_runs_as_wass; then
        "$visudo" -c
        echo 'Hue is already running as wass and the restart rule is installed.'
        exit 0
    fi
    echo 'A setup file already exists or Hue is in a different state. Review the existing configuration.' >&2
    exit 1
fi

"$systemctl" is-active --quiet "$unit"
"$systemctl" show "$unit" -p ExecStart --value | grep -Fq '/home/wass/raspi/py/hue/hue.py'
"$visudo" -c
"$visudo" -cf "$work/sudoers"
/usr/sbin/runuser -u "$service_user" -- /usr/bin/python3 -B -c 'import phue, paho.mqtt.client'
/usr/sbin/runuser -u "$service_user" -- test -r "$service_home/.python_hue"

if [[ -L $log_file || ( -e $log_file && ! -f $log_file ) ]]; then
    echo "Unexpected Hue log file type at $log_file." >&2
    exit 1
fi
if [[ -f $log_file ]] && ! /usr/sbin/runuser -u "$service_user" -- test -w "$log_file"; then
    log_owner=$(stat -c '%u:%g' -- "$log_file")
    chown --no-dereference "$service_user:$service_user" "$log_file"
fi

install -d -m 0755 "$dropin_dir"
dropin_added=1
install -o root -g root -m 0644 "$work/hue.conf" "$dropin"
"$systemctl" daemon-reload
"$systemctl" restart "$unit"

ready=0
for (( attempt = 0; attempt < 30; attempt++ )); do
    pid=$("$systemctl" show "$unit" -p MainPID --value)
    if "$systemctl" is-active --quiet "$unit" && hue_runs_as_wass &&
        journalctl -b "_SYSTEMD_UNIT=$unit" "_PID=$pid" --no-pager -o cat |
        grep -F 'mqtt> connected with result code 0' >/dev/null; then
        ready=1
        break
    fi
    sleep 1
done
if (( ! ready )); then
    echo 'Hue did not connect to MQTT as wass within 30 seconds.' >&2
    exit 1
fi

rule_added=1
install -o root -g root -m 0440 "$work/sudoers" "$sudo_rule"
"$visudo" -c
echo 'Hue is running as wass and connected to MQTT.'
echo 'Passwordless restart: sudo -n /usr/bin/systemctl restart hue.service'
