#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import sys
import time
import urllib.request
import uuid

MQTT = ["-h", "127.0.0.1"]
PREFIX = "lzig/"
API = "http://127.0.0.1:8077/api/home/v1"
EXTENSIONS = {"battery_voltage_telemetry.js", "living_valve_telemetry.js", "office_valve_attributes.js"}


def retained(topic):
    payload = subprocess.check_output(
        ["mosquitto_sub", *MQTT, "-C", "1", "-W", "2", "-t", PREFIX + topic],
        text=True, timeout=4, stderr=subprocess.DEVNULL,
    )
    return json.loads(payload)


def current_registry():
    info = retained("bridge/info")
    devices = retained("bridge/devices")
    registry = sorted(device["ieee_address"] for device in devices)
    if not registry or len(registry) != len(set(registry)):
        raise ValueError("Invalid Zigbee device registry")
    return {"version": info["version"], "coordinator": info["coordinator"]["ieee_address"], "devices": registry}


def coordinator_health():
    transaction = str(uuid.uuid4())
    sub = subprocess.Popen(
        ["mosquitto_sub", *MQTT, "-R", "-W", "5", "-t", PREFIX + "bridge/response/health_check"],
        text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(0.2)
        t0 = time.monotonic()
        subprocess.run(
            ["mosquitto_pub", *MQTT, "-t", PREFIX + "bridge/request/health_check",
             "-m", json.dumps({"transaction": transaction})],
            check=True, timeout=3, capture_output=True,
        )
        for line in sub.stdout:
            response = json.loads(line)
            if response.get("transaction") == transaction:
                if response.get("status") == "ok" and response.get("data", {}).get("healthy") is True:
                    return round(1000 * (time.monotonic() - t0), 1)
                break
    finally:
        sub.terminate()
        sub.wait(timeout=3)
    raise ValueError("No matching healthy coordinator response")


def api_state():
    with urllib.request.urlopen(API + "/state", timeout=4) as response:
        return json.load(response)


def verify_once(expected, target, started_ms):
    current = current_registry()
    if current["version"] != target:
        raise ValueError("Expected Zigbee2MQTT version has not appeared on MQTT")
    if expected["coordinator"] != current["coordinator"]:
        raise ValueError("Coordinator identity changed")
    if expected["devices"] != current["devices"]:
        raise ValueError("Paired device identities changed")
    state = retained("bridge/state")
    if state != "online" and state.get("state") != "online":
        raise ValueError("Bridge has not announced online")

    if target == "2.14.4":
        loaded = {extension["name"] for extension in retained("bridge/extensions")}
        if not EXTENSIONS.issubset(loaded):
            raise ValueError("The three local extensions are not present in the registry")
        office = retained("valve-diagnostics/office/recovery/observer")
        living = retained("valve-diagnostics/livingroom/observer")
        if office["startedAtMs"] < started_ms or living["startedAt"] < started_ms:
            raise ValueError("The thermostat observers have not published since cutover")
    latency = coordinator_health()
    api = api_state()
    if api.get("brokerConnected") is not True:
        raise ValueError("Home API has not confirmed the MQTT connection")
    if api.get("zigbee2mqttHealthy") is not True:
        raise ValueError("Home API has not confirmed the new coordinator heartbeat")
    print(f"Verified Zigbee2MQTT {target}, same coordinator and {len(current['devices'])} registry entries.", flush=True)
    print(f"New coordinator health response: {latency} ms. Home API reports MQTT and Zigbee healthy.", flush=True)
    if target == "2.14.4":
        print("All three local extensions registered; both thermostat observers published after startup.", flush=True)


def main():
    action, filename, *rest = sys.argv[1:]
    baseline = Path(filename)
    if action == "record":
        registry = current_registry()
        if registry["version"] != "1.37.1":
            raise ValueError("The production baseline is not 1.37.1")
        baseline.write_text(json.dumps(registry), encoding="utf-8")
        print(f"Recorded private baseline with {len(registry['devices'])} registry entries.", flush=True)
        return

    target, started, timeout = rest
    expected = json.loads(baseline.read_text(encoding="utf-8"))
    deadline = time.monotonic() + int(timeout)
    previous = None
    while time.monotonic() < deadline:
        try:
            verify_once(expected, target, int(started))
            return
        except (OSError, ValueError, KeyError, AttributeError, subprocess.SubprocessError) as error:
            reason = str(error) if type(error) is ValueError else type(error).__name__
            if reason != previous:
                print(f"Waiting for {target}: {reason}", flush=True)
                previous = reason
            time.sleep(2)
    raise SystemExit(f"Verification expired for Zigbee2MQTT {target}")


if __name__ == "__main__":
    main()
