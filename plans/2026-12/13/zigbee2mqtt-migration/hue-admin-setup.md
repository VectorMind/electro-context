# Passwordless Hue restart on Silent

The existing `hue.service` starts as root and reads Python code from the `wass` checkout. Run Hue as `wass` before granting a passwordless restart. On 2026-12-13, Python imported both Hue and MQTT dependencies as `wass`, the Hue credential file was readable, and the bridge responded to an unprivileged ping. The current daily log is root-owned and needs to be writable by the service account.

The [one-time setup script](silent-hue-setup.sh) applies the configuration, restarts Hue, and waits for an MQTT connection before installing the sudoers entry. Run it from a terminal on Silent with `sudo /usr/bin/bash ~/silent-hue-setup.sh`. The current log ownership and both configuration files are restored if setup fails after making changes.

The same setup can be applied manually from a terminal on Silent. First update the current log ownership and create a named systemd drop-in.

```sh
logfile="/home/wass/share/hue-$(date +%Y.%m.%d).log"
if [ -f "$logfile" ]; then
    sudo chown --no-dereference wass:wass "$logfile"
fi
sudo install -d -m 0755 /etc/systemd/system/hue.service.d
sudoedit /etc/systemd/system/hue.service.d/10-run-as-wass.conf
```

Save these lines in the drop-in.

```ini
[Service]
User=wass
Group=wass
NoNewPrivileges=yes
```

Load the drop-in, restart Hue and verify the process owner. Confirm the journal shows the Hue bridge and MQTT connection, then press an Office or hallway switch once.

```sh
sudo systemctl daemon-reload
sudo systemctl restart hue.service
systemctl is-active hue.service
ps -o user,group,pid,comm -p "$(systemctl show -p MainPID --value hue.service)"
journalctl -u hue.service -n 40 --no-pager
```

After confirming the process runs as `wass`, use `sudo visudo -f /etc/sudoers.d/codex-hue` and add the exact restart command.

```sudoers
wass ALL=(root) NOPASSWD: /usr/bin/systemctl restart hue.service
```

Run `sudo visudo -c`. From the ordinary `wass` session, `sudo -n /usr/bin/systemctl restart hue.service` should now work. Confirm the new process still uses the `wass` account.

To roll back, remove `/etc/sudoers.d/codex-hue` first, then remove `/etc/systemd/system/hue.service.d/10-run-as-wass.conf`. Run `sudo visudo -c`, `sudo systemctl daemon-reload` and `sudo systemctl restart hue.service`. Root can open the same daily log after rollback.
