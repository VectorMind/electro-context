# Zigbee reporting inventory

Assessment on Silent on 2026-12-13. Zigbee2MQTT 2.14.4, zigbee-herdsman 11.3.0 and zigbee-herdsman-converters 26.139.0. The live registry contains 44 devices plus the coordinator. Thirteen devices have 75 saved reporting rows, covering 59 distinct device/endpoint/cluster/attribute combinations. The other 31 devices have zero saved rows. The coordinator is the report receiver. The machine-readable inventory is in the Home Automation checkout at `zigbee2mqtt/reporting-inventory.yaml`. [Live Reporting page](http://10.0.0.91:8030/#/reporting)

The Reporting table renders `lzig/bridge/devices → endpoints → configured_reportings`. The add-rule device picker takes the full registry and offers the selected device’s endpoint IDs and any endpoint aliases from its definition. This makes an endpoint selectable even when its hardware or firmware cannot accept Configure Reporting for the selected attribute. A saved rule is evidence of a stored configuration and a received report is evidence that the attribute reached the coordinator. Device read-back and sustained cadence are separate checks. [Zigbee2MQTT reporting API](https://www.zigbee2mqtt.io/guide/usage/mqtt_topics_and_messages.html#zigbee2mqtt-bridge-request-device-reporting-configure)

## Defaults and saved settings by model

Each tuple is **minimum seconds / maximum seconds / raw ZCL change**. All saved rules and converter attempts in this inventory are on endpoint **1**. The converter column gives the attempts for the installed version and observed fingerprints. Actual device factory intervals for self-managed reports remain unknown. An observed attribute report can occur with zero saved rows.

| Zigbee2MQTT model | Devices | Installed converter defaults | Saved in the live registry | Endpoint evidence |
| --- | ---: | --- | --- | --- |
| `IH-K009` | 4 | Tuya initialization and battery percentage `3600/65000/10` | 0 each | EP1 advertises temperature, humidity and battery. Temperature/humidity reports were received. Configure Reporting is unverified. |
| `LCZ030` | 1 | Tuya initialization and bindings for Basic, battery, temperature, humidity and manufacturer cluster. Illuminance `10/3600/5`. | 0 | EP1 reports temperature, humidity, illuminance and battery. Its interview omits the temperature and humidity clusters. EP2 has an empty descriptor. Configure Reporting is unverified. |
| `MCCGQ11LM` | 5 | Contact changes and device check-ins. Converter models roughly hourly check-ins. | 0 each | EP1 sends contact/check-in frames. There is no verified report interval to configure. |
| `NAS-WR01B` | 1 | `TS011F_plug_1` white label for `_TZ3000_gjnozsaz`. Four metering rules below. | 8, four unique | EP1 electrical and metering reports verified. EP242 advertises Green Power output. |
| `SNZB-02B` | 3 | Temperature `5/3600/20` (0.20 °C), humidity `5/3600/100` (1 percentage point RH), battery percentage `3600/65000/10` (5 percentage points). | 3 each. Temperature `10/3600/100` (1.00 °C), humidity `10/3600/100`, battery matches converter. | EP1 has all three saved rules. Temperature/humidity cadence observed on two devices. |
| `SPZB0001` | 5 | Thermostat rules below, plus battery percentage `3600/65000/1`. | 6 each. Thermostat rules match. The battery percentage rule is absent on all five. | EP1 thermostat reports verified. The battery cluster is bound and configurable battery reporting remains unverified. |
| `TH02Z` | 1 | `WSD500A` white label. Tuya initialization with device-managed temperature, humidity and battery reports. | 0 | EP1 advertises temperature, humidity and battery. Configure Reporting is unverified. |
| `TS011F_plug_1` | 3 | Four metering rules below for these fingerprints. | 8 each, four unique per device | EP1 electrical and metering reports verified. EP242 advertises Green Power output. |
| `TS011F_plug_3` | 5 | Electrical measurement polling every 60 s by default. Energy polling depends on firmware. | 0 each | EP1 returns polled measurements. The firmware family lacks reliable configurable electrical reporting. EP242 advertises Green Power output. |
| `TS0121_plug` | 1 | Attempts four metering rules and also polls electrical measurements every 60 s by default. | 4 | EP1 delivered direct metering reports and polled measurements. EP242 advertises Green Power output. |
| `WSD500A` | 4 | Tuya initialization with device-managed temperature, humidity and battery reports. | 0 each | EP1 advertises temperature, humidity and battery. Configure Reporting is unverified. |
| `WXKG02LM_rev2` | 1 | Rocker events and device check-ins. | 0 | EP1, 2 and 3 advertise event-related clusters. Configurable reporting is unverified. |
| `WXKG03LM_rev2` | 6 | Rocker events and device check-ins. | 0 each | EP1, 2 and 3 advertise event-related clusters. Configurable reporting is unverified. |
| `WXKG07LM` | 1 | Rocker events and device check-ins. | 0 | EP1 left, EP2 right, EP3 both. Configurable reporting is unverified. |
| `WXKG11LM` | 2 | Button events and device check-ins. | 0 each | EP1 advertises multistate input and basic clusters. Configurable reporting is unverified. |
| `WXKG12LM` | 1 | Button and shake events and device check-ins. | 0 | EP1 has an empty descriptor. Device check-ins were observed. |

Metering rules on the report-capable plugs are `rmsVoltage 5/3600/5`, `rmsCurrent 5/3600/50` and `activePower 5/3600/10` in `haElectricalMeasurement`, plus `currentSummDelivered 5/3600/257` in `seMetering`. The eight-row devices store an extra copy of each, with the older energy threshold represented as `[1, 1]` alongside `257`. The TV database entry uses both null and omitted manufacturer codes for otherwise matching rows. Count one stream per attribute while preserving each stored row for drift comparison. [Tuya polling variant](https://www.zigbee2mqtt.io/devices/TS011F_plug_3.html)

The six thermostat rules are `localTemp`, `pIHeatingDemand`, `occupiedHeatingSetpoint` and `unoccupiedHeatingSetpoint` at `0/3600/10`, `currentHeatingSetpoint` at `0/3600/25` and `hostFlags` at `0/3600/1`. The last two use manufacturer-specific attributes. The evidence archive contains the relevant installed converter excerpts. [Assessment evidence record](../../plans/2026-12/13/zigbee-reporting/implementation.md)

## Reporting violations and network observations

From **11:27:12 to 15:18:00 CET** on 2026-12-13, Zigbee2MQTT logged **4,632 inbound `attributeReport` frames**. The check matched IEEE identity via the registry, endpoint, cluster and attribute. It excluded read responses from reporting cadence and examined them separately for polling. MQTT state, Influx rows and `last_seen` can carry cached values or refer to other traffic on the same device. The device-level `lastSeen` below comes from the live database. No 65,000-second battery interval could be assessed in this window.

| Device or cohort | Expected | Measured | Assessment |
| --- | --- | --- | --- |
| **Balcony weather** | Temperature and humidity every ≤60 min | Zero inbound frames in 3 h 50 min 48 s. Database last contact 03:15:41 CET. Existing bind attempts for temperature timed out at 12:26:24 and 12:26:35 CET. | Both hourly rules missed. Check device power and reachability before changing intervals. Cause remains open. |
| Living window weather and Bathroom weather | Temperature and humidity every ≤60 min | Largest closed gaps 60 min 22 s and 60 min 6 s respectively. | Small repeatable overruns. Both sensors supplied both streams. |
| Five Eurotronic valves | Six attributes each at ≤60 min | All 30 streams reported. Largest closed gaps per valve 60 min 5 s to 60 min 14 s. | Small repeatable overruns on 28 streams. Living and Office demand stayed below the hourly maximum. |
| TV, Entrance, Wi-Fi mesh and Sonos Front sockets | Four metering attributes each at ≤60 min | Largest closed gap by device 5 min 28 s to 5 min 30 s. TV alone sent 1,931 current reports, about 42% of all report frames. | No maximum-interval miss. TV had 63 receive gaps below its stored 5 s minimum at one-second log resolution. Retransmissions and timing effects need checking before attributing these gaps to the device’s reporting engine. |
| Poster socket | Four metering attributes at ≤60 min, plus 60 s polling | All four direct-report streams had a largest closed gap of 59 min 58 s. Electrical read responses had a maximum gap of 74 s. | Direct-report maxima met in the window. |
| Dryer socket | Nominal 60 s electrical polling | 222 electrical read responses. Maximum gap 144 s between 13:29:52 and 13:32:16 CET. The other four `TS011F_plug_3` devices each had 230 responses and a 61 s maximum gap. Z-Stack logged 24 response timeout events for the Dryer, including retries. | Intermittent poll delay. Track separately from configured reporting. |
| Balcony window right | Device-managed check-ins | Zero inbound frames. Database last contact 2025-11-30 14:37:25 CET. Peer contacts each sent four or five frames. | Check whether this contact is still installed and expected to participate. It has no configured interval to violate. |

Of the **56 saved hourly attribute streams**, 22 stayed within the maximum, 32 had closed gaps up to 22 s over, and two from Balcony weather were silent throughout. Every other device except Balcony window right produced inbound frames. These observations cover the post-cutover sample only and establish received cadence at the coordinator.

## Device endpoint inventory

**Saved** means Zigbee2MQTT has reporting rules for the listed attributes. **Candidate** means relevant clusters are listed or reports were seen, with no acceptance test for Configure Reporting. Event and polling rows use their own freshness signals. Endpoints with empty descriptors or only Green Power output supply no candidate application measurement.

| Device | IEEE | Model | Endpoints and reporting evidence |
| --- | --- | --- | --- |
| balcony door | `0x00158d0002518c83` | `MCCGQ11LM` | EP1 contact events and check-ins |
| balcony weather | `0xa4c13822abe8ffff` | `SNZB-02B` | EP1 saved temperature, humidity, battery |
| balcony window right | `0x00158d0002760208` | `MCCGQ11LM` | EP1 contact events and check-ins |
| bathroom heat | `0x00158d0001922d10` | `SPZB0001` | EP1 saved thermostat. battery candidate |
| bathroom weather | `0xa4c1382264e4ffff` | `SNZB-02B` | EP1 saved temperature, humidity, battery |
| bed light button | `0x00158d0001ef6374` | `WXKG11LM` | EP1 button events and check-ins |
| bedroom double switch | `0x00158d000aca3ac3` | `WXKG07LM` | EP1, 2, 3 rocker events/check-ins |
| bedroom heat | `0x00158d0001922d4f` | `SPZB0001` | EP1 saved thermostat. battery candidate |
| bedroom heater weather | `0xa4c1386a06d60149` | `WSD500A` | EP1 candidate (temperature, humidity, battery) |
| bedroom switch | `0x00158d00028cad58` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| bedroom weather | `0xa4c13873ef8be4ee` | `WSD500A` | EP1 candidate (temperature, humidity, battery) |
| bedroom window | `0x00158d00041a3bfe` | `MCCGQ11LM` | EP1 contact events and check-ins |
| bedroom window weather | `0xa4c13869ef746e93` | `IH-K009` | EP1 candidate (temperature, humidity, battery) |
| dryer socket | `0xa4c13861d5eebaab` | `TS011F_plug_3` | EP1 polled electrical measurements. EP242 Green Power output |
| entrance socket | `0xa4c138cbd86e46eb` | `TS011F_plug_1` | EP1 saved metering. EP242 Green Power output |
| hallway corridor switch | `0x00158d00012a781d` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| hallway entrance switch | `0x00158d000454de0a` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| hallway living switch | `0x00158d00046514c5` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| kitchen heat | `0x00158d0001922ce9` | `SPZB0001` | EP1 saved thermostat. battery candidate |
| kitchen weather | `0xa4c1381529fb2ebb` | `WSD500A` | EP1 candidate (temperature, humidity, battery) |
| lifx socket | `0x540f57fffe19e9f3` | `TS011F_plug_3` | EP1 polled electrical measurements. EP242 Green Power output |
| living double switch | `0x00158d0004570435` | `WXKG02LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| living trv | `0xcca823fffe2a1ebc` | `SBTR-001AEU` | EP1 saved thermostat. Replaced `living heat` on 2026-12-18 |
| living heater weather | `0xa4c138196b4c3f43` | `WSD500A` | EP1 candidate (temperature, humidity, battery) |
| living weather | `0xa4c138805b323a5b` | `IH-K009` | EP1 candidate (temperature, humidity, battery) |
| living window weather | `0xa4c138226e20ffff` | `SNZB-02B` | EP1 saved temperature, humidity, battery |
| office heat | `0x00158d0001922d22` | `SPZB0001` | EP1 saved thermostat. battery candidate |
| office heater weather | `0xa4c138d7bd6548ba` | `TH02Z` | EP1 candidate (temperature, humidity, battery) |
| office switch | `0x00158d00028f7fb5` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| office weather | `0xa4c138edf0196e4f` | `IH-K009` | EP1 candidate (temperature, humidity, battery) |
| office window left | `0x00158d0004237aad` | `MCCGQ11LM` | EP1 contact events and check-ins |
| office window right | `0x00158d0004240973` | `MCCGQ11LM` | EP1 contact events and check-ins |
| office window weather | `0xa4c138ad2768cbf6` | `IH-K009` | EP1 candidate (temperature, humidity, battery) |
| pc button | `0x00158d0001e7a12b` | `WXKG11LM` | EP1 button events and check-ins |
| pc socket | `0x540f57fffe1667a2` | `TS011F_plug_3` | EP1 polled electrical measurements. EP242 Green Power output |
| poster socket | `0xcc86ecfffe4e9bc0` | `TS0121_plug` | EP1 saved metering and electrical polling. EP242 Green Power output |
| sonos button | `0x00158d0001eb9b32` | `WXKG12LM` | EP1 empty descriptor, check-ins observed |
| sonos front socket | `0xa4c138ace79d4f0d` | `NAS-WR01B` | EP1 saved metering. EP242 Green Power output |
| sonos rear socket | `0xa4c1380bba7bd294` | `TS011F_plug_3` | EP1 polled electrical measurements. EP242 Green Power output |
| toilet switch | `0x00158d000171876f` | `WXKG03LM_rev2` | EP1, 2, 3 rocker events/check-ins |
| tv socket | `0xa4c1384cac03c4d4` | `TS011F_plug_1` | EP1 saved metering. EP242 Green Power output |
| washing machine socket | `0xa4c138f28ef03998` | `TS011F_plug_3` | EP1 polled electrical measurements. EP242 Green Power output |
| weather squared display | `0xb4e3f9fffe07b4c2` | `LCZ030` | EP1 candidate (temperature/humidity received, illuminance and battery advertised). EP2 empty |
| wifi mesh socket | `0xa4c1382c1c02a24d` | `TS011F_plug_1` | EP1 saved metering. EP242 Green Power output |
