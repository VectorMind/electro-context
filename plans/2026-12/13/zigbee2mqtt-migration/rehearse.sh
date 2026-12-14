#!/bin/bash
set -euo pipefail
umask 077

stage="$HOME/.local/share/zigbee2mqtt-staging/2.14.4"
app="$stage/app"
node="$stage/node/bin/node"
source=/opt/zigbee2mqtt/data
mode=${1:-rehearse}
case "$mode" in
    rehearse)
        ;;
    prepare-live)
        test "$(systemctl show zigbee2mqtt.service -p ActiveState --value)" = inactive
        test ! -e "$stage/live-data"
        ;;
    *)
        exit 64
        ;;
esac
work=$(mktemp -d "$stage/rehearsal.XXXXXX")
log="$work/validation.log"
data="$work/data"
mkdir "$data"
export ZIGBEE2MQTT_DATA="$data"
if [ "$mode" = prepare-live ]; then
    rsync -a --exclude=/log/ -- "$source/" "$data/"
else
    cp -p "$source/configuration.yaml" "$source/database.db" "$source/coordinator_backup.json" "$source/state.json" "$data/"
fi
cp -p "$data/configuration.yaml" "$work/configuration.original.yaml"
mkdir -p "$data/external_extensions"

python3 - "$source" "$data" <<'PY'
from pathlib import Path
import sys

source, target = map(Path, sys.argv[1:])
names = ('battery_voltage_telemetry.js', 'office_valve_attributes.js', 'living_valve_telemetry.js')
for name in names:
    original = (source / 'extension' / name).read_text(encoding='utf-8')
    old = 'eventBus, settings, logger)'
    new = 'eventBus, enableDisableExtension, restartCallback, addExtension, settings, logger)'
    if original.count(old) != 1:
        raise ValueError(f'Unexpected constructor for {name}')
    original = original.replace(old, new)
    if '{ retain: ' not in original:
        raise ValueError(f'Unexpected publish options for {name}')
    for retain in ('true', 'false'):
        original = original.replace(f'{{ retain: {retain} }}', f'{{ clientOptions: {{ retain: {retain} }} }}')
    (target / 'external_extensions' / name).write_text(original, encoding='utf-8')
PY

cd "$app"
if ! "$node" - "$work" > "$log" 2>&1 <<'JS'
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const yaml = require('js-yaml');
const original = yaml.load(fs.readFileSync(path.join(process.argv[2], 'configuration.original.yaml'), 'utf8'));
const migration = require('./dist/util/settingsMigration');
const settings = require('./dist/util/settings');
const EventBus = require('./dist/eventBus').default;
const MQTT = require('./dist/mqtt').default;
const logger = require('./dist/util/logger').default;

migration.migrateIfNecessary();
const migrated = settings.getPersistedSettings();
assert.equal(migrated.mqtt.base_topic, original.mqtt.base_topic);
assert.equal(migrated.mqtt.server, original.mqtt.server);
assert.equal(migrated.serial.port, original.serial.port);
for (const key of ['channel', 'pan_id', 'ext_pan_id', 'network_key']) {
    assert.deepEqual(migrated.advanced[key], original.advanced[key]);
}
const deviceNames = config => Object.fromEntries(Object.entries(config.devices).map(([id, device]) => [id, device.friendly_name]));
assert.deepEqual(deviceNames(migrated), deviceNames(original));
const compiledLoader = fs.readFileSync('./dist/extension/externalJS.js', 'utf8');
assert.ok(!compiledLoader.includes('this.eventBus.onMQTTMessage(this, this.onMQTTMessage)'));
settings.set(['serial', 'adapter'], original.serial.adapter ?? 'zstack');
settings.set(['advanced', 'enable_external_js'], true);
const issues = settings.validate();
if (issues.length) throw new Error(issues.join('\n'));
logger.init();

async function exercise() {
    const eventBus = new EventBus();
    const mqtt = new MQTT(eventBus);
    // Stub only the network send. Publish option handling is the staged release's implementation.
    const published = [];
    mqtt.client = {publishAsync: async (topic, body, options) => published.push({topic, body, options})};
    const extensionDir = path.join(process.env.ZIGBEE2MQTT_DATA, 'external_extensions');
    const constructors = Object.fromEntries(fs.readdirSync(extensionDir).map(file =>
        [file, require(path.join(extensionDir, file))]));
    const instances = Object.values(constructors).map(Extension =>
        new Extension(null, mqtt, null, null, eventBus, null, null, null, settings, logger));
    try {
        instances.forEach(extension => extension.start());
        eventBus.emitDeviceMessage({
            device: {name:'living heat', zh:{modelID:'SPZB0001', type:'EndDevice', ieeeAddr:'0x0011223344556677'}},
            type:'attributeReport', cluster:'hvacThermostat', endpoint:{ID:1},
            data:{pIHeatingDemand:128, 16387:2200},
        });
        eventBus.emitDeviceMessage({
            device: {name:'test battery', zh:{modelID:'test', type:'EndDevice', ieeeAddr:'0x0011223344556677'}},
            type:'attributeReport', cluster:'genPowerCfg', endpoint:{ID:1},
            data:{batteryVoltage:30},
        });
        await new Promise(resolve => setImmediate(resolve));
        const find = suffix => published.find(item => item.topic.endsWith(suffix));
        const demand = find('/valve-diagnostics/livingroom/heating_demand');
        const target = find('/valve-diagnostics/livingroom/current_heating_setpoint');
        const battery = find('/battery-observation/0x0011223344556677');
        assert.equal(JSON.parse(demand.body).valuePct, 50);
        assert.equal(demand.options.retain, true);
        assert.equal(JSON.parse(target.body).valueC, 22);
        assert.equal(JSON.parse(battery.body).voltage, 3000);
        assert.equal(battery.options.retain, false);
        assert.ok(find('/valve-diagnostics/livingroom/report'));
    } finally {
        instances.forEach(extension => extension.stop());
    }
}
exercise().catch(error => { console.error(error.message); process.exitCode = 1; });
JS
then
    printf 'Offline rehearsal failed. Private validation log: %s\n' "$log" >&2
    exit 1
fi

printf 'Offline configuration and extension rehearsal passed: %s\n' "$work"
if [ "$mode" = prepare-live ]; then
    mv -T -- "$data" "$stage/live-data"
    printf 'Validated live candidate data prepared. Old data remains in %s\n' "$source"
fi
