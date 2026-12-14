#!/usr/bin/env python3
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.request

root = Path.home()
config = root / ".config/home-automation-api/config.json"
old_path = "/opt/zigbee2mqtt/data/state.json"
new_path = root / ".local/share/zigbee2mqtt-staging/2.14.4/live-data/state.json"
unit = "home-automation-api.service"
original = config.read_bytes()
mode = config.stat().st_mode & 0o777
settings = json.loads(original)
url = f"http://127.0.0.1:{settings['listen_port']}/api/home/v1"
backup = Path(sys.argv[1]) / "home-api-config.before.json"


def atomic_write(contents):
    with tempfile.NamedTemporaryFile(dir=config.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(contents)
        os.fchmod(handle.fileno(), mode)
    temporary.replace(config)


def restart_and_verify():
    subprocess.run(["systemctl", "--user", "restart", unit], check=True, timeout=15)
    deadline = time.monotonic() + 40
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url + "/state", timeout=3) as response:
                status = json.load(response)
            if status.get("brokerConnected") and status.get("zigbee2mqttHealthy") and status.get("roomClimate"):
                with urllib.request.urlopen(url + "/batteries", timeout=4) as response:
                    if json.load(response).get("available"):
                        return
        except (OSError, ValueError):
            pass
        time.sleep(2)
    raise RuntimeError("The Home API did not recover its state and batteries response")


if not new_path.is_file():
    raise SystemExit("The new Zigbee state cache does not exist")
configured = settings.get("battery_zigbee_state_path", old_path)
if configured == str(new_path):
    raise SystemExit("Home API already points to the new Zigbee cache")
if configured != old_path:
    raise SystemExit("The Home API has a custom Zigbee cache path")
with backup.open("xb") as handle:
    os.fchmod(handle.fileno(), 0o600)
    handle.write(original)
settings["battery_zigbee_state_path"] = str(new_path)
if config.read_bytes() != original:
    raise SystemExit("Home API configuration changed during preparation")
atomic_write((json.dumps(settings, indent=2) + "\n").encode())
try:
    restart_and_verify()
except (OSError, RuntimeError, subprocess.SubprocessError):
    atomic_write(original)
    restart_and_verify()
    raise
print("Home API uses the new Zigbee state cache. State and batteries verified.")
