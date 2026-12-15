# Zigbee protocol version inventory

Live registry fingerprints checked on Silent on 2026-12-15. The table covers the 48 nodes in the latest network map. The claimed protocol version means documented support for the product or family. Per-unit conformance and capabilities were not measured. Unknown entries have live Zigbee identity evidence and no sufficiently specific protocol revision source. Zigbee Home Automation profile ID, the Basic cluster's ZCL and StackVersion attributes, firmware strings and OEM prefixes do not independently establish a Zigbee certification version. [Zigbee Cluster Library specification](https://csa-iot.org/wp-content/uploads/2019/12/07-5123-06-zigbee-cluster-library-specification.pdf#page=103)

The parent column uses the 2026-12-15 14:36:29 CET Zigbee2MQTT raw network-map response from Silent’s journal. It contains 152 links. The table uses neighbor entries marked **child**, with LQI in parentheses. A router entry describes the relationship reported in that snapshot. Mesh routes can change independently. For a sleepy device, an unknown parent means the scan returned no child relationship for it. The [earlier Health baseline](baseline.md) retains the pre-scan 46-node snapshot.

| Device | Zigbee2MQTT model or coordinator | Reported model / manufacturer | Firmware | Supported version and source | Parent in map (LQI) |
| --- | --- | --- | --- | --- | --- |
| balcony door | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | `3000-0001` | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | Coordinator (133) |
| balcony weather | `SNZB-02B` | `SNZB-02B` / `SONOFF` | `1.0.5` | Zigbee 3.0 ([SONOFF thermometer](#evidence)) | sonos front socket (103) |
| balcony window left | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | — | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | sonos front socket (148) |
| balcony window right | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | `3000-0001` | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | Unknown |
| bathroom heat | `SPZB0001` | `SPZB0001` / `Eurotronic` | `18181120` | Unknown ([Eurotronic thermostat](#evidence)) | pc socket (143) |
| bathroom weather | `SNZB-02B` | `SNZB-02B` / `SONOFF` | `1.0.5` | Zigbee 3.0 ([SONOFF thermometer](#evidence)) | dryer socket (124) |
| bed light button | `WXKG11LM` | `lumi.remote.b1acn01` / `LUMI` | `3000-0001` | Unknown ([Aqara mini switch](#evidence)) | washing machine socket (78) |
| bedroom double switch | `WXKG07LM` | `lumi.remote.b286acn02` / `LUMI` | `3000-0001` | Unknown | lifx socket (139) |
| bedroom heat | `SPZB0001` | `SPZB0001` / `Eurotronic` | `18181120` | Unknown ([Eurotronic thermostat](#evidence)) | lifx socket (168) |
| bedroom heater weather | `WSD500A` | `TS0201` / `_TZ3000_xr3htd96` | — | Zigbee 3.0 · model listing ([WSD500A listing](#evidence)) | poster socket (120) |
| bedroom switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | washing machine socket (60) |
| bedroom weather | `WSD500A` | `TS0201` / `_TZ3000_xr3htd96` | — | Zigbee 3.0 · model listing ([WSD500A listing](#evidence)) | poster socket (246) |
| bedroom window | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | `3000-0001` | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | Unknown |
| bedroom window weather | `IH-K009` | `TS0201` / `_TZ3000_akqdg6g7` | — | Unknown ([IH-K009 listing](#evidence)) | poster socket (129) |
| Coordinator | `ZBDongle-P` | — | `20210708` | Zigbee 3.0 ([SONOFF coordinator](#evidence)) | Network root |
| dryer socket | `TS011F_plug_3` | `TS011F` / `_TZ3000_gjnozsaz` | — | Unknown ([TS011F fingerprints](#evidence)) | No child relationship reported |
| entrance door | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | — | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | Coordinator (108) |
| entrance socket | `TS011F_plug_1` | `TS011F` / `_TZ3000_w0qqde0g` | `1.0.14` | Unknown ([TS011F fingerprints](#evidence)) | No child relationship reported |
| hallway corridor switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | sonos front socket (85) |
| hallway entrance switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | poster socket (197) |
| hallway living switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | Coordinator (128) |
| kitchen heat | `SPZB0001` | `SPZB0001` / `Eurotronic` | `18181120` | Unknown ([Eurotronic thermostat](#evidence)) | sonos front socket (81) |
| kitchen weather | `WSD500A` | `TS0201` / `_TZ3000_xr3htd96` | — | Zigbee 3.0 · model listing ([WSD500A listing](#evidence)) | sonos front socket (115) |
| kitchen window | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | — | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | tv socket (94) |
| lifx socket | `TS011F_plug_3` | `TS011F` / `_TZ3000_dpo1ysak` | — | Unknown ([TS011F fingerprints](#evidence)) | No child relationship reported |
| living double switch | `WXKG02LM_rev2` | `lumi.remote.b286acn01` / `LUMI` | `3000-0001` | Unknown ([Aqara double rocker](#evidence)) | Coordinator (131) |
| living heat | `SPZB0001` | `SPZB0001` / `Eurotronic` | `18181120` | Unknown ([Eurotronic thermostat](#evidence)) | Coordinator (118) |
| living heater weather | `WSD500A` | `TS0201` / `_TZ3000_xr3htd96` | — | Zigbee 3.0 · model listing ([WSD500A listing](#evidence)) | tv socket (78) |
| living weather | `IH-K009` | `TS0201` / `_TZ3000_akqdg6g7` | — | Unknown ([IH-K009 listing](#evidence)) | sonos rear socket (118) |
| living window weather | `SNZB-02B` | `SNZB-02B` / `SONOFF` | `1.0.5` | Zigbee 3.0 ([SONOFF thermometer](#evidence)) | wifi mesh socket (91) |
| office heat | `SPZB0001` | `SPZB0001` / `Eurotronic` | `18181120` | Unknown ([Eurotronic thermostat](#evidence)) | lifx socket (189) |
| office heater weather | `TH02Z` | `TS0201` / `_TZ3000_fllyghyj` | — | Unknown | lifx socket (151) |
| office switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | dryer socket (136) |
| office weather | `IH-K009` | `TS0201` / `_TZ3000_akqdg6g7` | — | Unknown ([IH-K009 listing](#evidence)) | dryer socket (72) |
| office window left | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | `3000-0001` | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | Unknown |
| office window right | `MCCGQ11LM` | `lumi.sensor_magnet.aq2` / `LUMI` | `3000-0001` | Zigbee 1.2 · secondary evidence ([Aqara contact sensor](#evidence)) | sonos front socket (66) |
| office window weather | `IH-K009` | `TS0201` / `_TZ3000_akqdg6g7` | — | Unknown ([IH-K009 listing](#evidence)) | lifx socket (155) |
| pc button | `WXKG11LM` | `lumi.remote.b1acn01` / `LUMI` | `3000-0001` | Unknown ([Aqara mini switch](#evidence)) | wifi mesh socket (33) |
| pc socket | `TS011F_plug_3` | `TS011F` / `_TZ3000_dpo1ysak` | — | Unknown ([TS011F fingerprints](#evidence)) | No child relationship reported |
| poster socket | `TS0121_plug` | `TS0121` / `_TZ3000_8nkb7mof` | — | Unknown | entrance socket (94) |
| sonos button | `WXKG12LM` | `lumi.sensor_switch.aq3` / `LUMI` | — | Unknown | tv socket (200) |
| sonos front socket | `NAS-WR01B` | `TS011F` / `_TZ3000_gjnozsaz` | `3.0.0` | Zigbee 3.0 · secondary evidence ([NEO plug listing](#evidence)) | No child relationship reported |
| sonos rear socket | `TS011F_plug_3` | `TS011F` / `_TZ3000_gjnozsaz` | — | Unknown ([TS011F fingerprints](#evidence)) | sonos front socket (124) |
| toilet switch | `WXKG03LM_rev2` | `lumi.remote.b186acn01` / `LUMI` | `3000-0001` | Unknown | lifx socket (184) |
| tv socket | `TS011F_plug_1` | `TS011F` / `_TZ3000_w0qqde0g` | `1.0.14` | Unknown ([TS011F fingerprints](#evidence)) | sonos front socket (221) |
| washing machine socket | `TS011F_plug_3` | `TS011F` / `_TZ3000_w0qqde0g` | — | Unknown ([TS011F fingerprints](#evidence)) | sonos front socket (60) |
| weather squared display | `LCZ030` | `TS0201` / `_TZ3000_qaaysllp` | — | Unknown ([LCZ030 fingerprint](#evidence)) | entrance socket (100) |
| wifi mesh socket | `TS011F_plug_1` | `TS011F` / `_TZ3000_w0qqde0g` | `1.1.0` | Unknown ([TS011F fingerprints](#evidence)) | No child relationship reported |

## Evidence

| Product evidence | Basis |
| --- | --- |
| SONOFF coordinator | [SONOFF ZBDongle-P](https://sonoff.tech/en-eu/products/sonoff-zigbee-3-0-usb-dongle-plus-zbdongle-p) lists Zigbee 3.0. Silent reports ZStack3x0 firmware 20210708. |
| SONOFF thermometer | [SONOFF manual](https://support.sonoff.tech/snzb-02b-usermanual/) and [CSA family listing](https://csa-iot.org/csa_product/sonoff-smart-thermometer-4/) name SNZB-02B. |
| Aqara contact sensor | [Aqara original specifications](https://www.aqara.com/us/product/door-and-window-sensor/specs/) name MCCGQ11LM and Zigbee without a revision. The [original/T1 comparison](https://domotics.sg/products/door-and-window-sensor) lists 1.2 for the original. |
| Eurotronic thermostat | [Eurotronic Spirit product resources](https://github.com/EUROTRONIC-Technology/Spirit-ZigBee) identify the product family. Exact Zigbee revision for Silent’s firmware remains unverified. |
| Aqara mini switch | [Aqara WXKG11LM specifications](https://www.aqara.com/en/product/wireless-mini-switch/specs/) say Zigbee without a revision. |
| Aqara double rocker | [Aqara WXKG02LM manual](https://cdn.cnbj2.fds.api.mi-img.com/cdn/aqara/website/manuals_en/Wireless%20Remote%20Switch%20%28Double%20Rocker%29%20Quick%20Start%20Guide.pdf#page=4) says Zigbee. There is no revision match established for the observed fingerprint. |
| WSD500A listing | [BSEED WSD500A listing](https://www.bseed.com/products/bseed-zigbee-smart-tuya-zigbee-temp-humidity-sensor) lists Zigbee 3.0. Silent’s exact OEM fingerprint and firmware are unverified against the listing. |
| NEO plug listing | [SmartThings community report](https://community.smartthings.com/t/help-needed-neo-coolcam-powerplug-16a-nas-wr01b-not-showing-power-monitoring/244048) quotes the NAS-WR01B listing and shows the matching TS011F / _TZ3000_gjnozsaz fingerprint. |
| TS011F fingerprints | [TS011F fingerprint compatibility](https://zigbee.blakadder.com/Tuya_TS011F.html) establishes a product family. Protocol revision is unverified for the installed OEM variants. |
| IH-K009 listing | [IH-K009 product listing](https://hobbyelectronica.nl/en/product/zigbee-temperatuur-en-vochtigheidssensor/) identifies a Zigbee product. Exact protocol revision unverified. |
| LCZ030 fingerprint | [Matching LCZ030 fingerprint](https://github.com/Koenkk/zigbee2mqtt/issues/9054) gives ZCL and stack attributes only. |
| Version unverified | Live model and fingerprint are available. No sufficiently specific version source was verified. |

The exact installed fingerprint and behavior govern the [reporting campaign](plan.md#reporting-expectations-and-alerts). Treat a protocol claim as descriptive metadata. Verify reporting support per attribute on the installed firmware.
