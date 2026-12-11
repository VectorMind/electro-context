# Battery device inventory

This inventory covers **34 Zigbee registrations**, **3 Hue accessories**, and **6 configured Thread devices**. The review list holds additional configured aliases whose installation needs confirmation.

Home Automation's `home-api/battery-inventory.yaml` holds the device identity, room, model and cell profile. This Markdown table describes the installed-device inventory and replacement parts.

## What needs confirmation

- Check the compartment labels on the four Tuya `TS0201 / _TZ3000_akqdg6g7` sensors and the four Thread SensorTags. The generic Tuya family includes different physical devices. The Thread design documents voltage telemetry but the installed cell is unverified.
- The Office heater weather `TH02Z` and square `LCZ030` display use community battery references. Check the compartments before relying on those cell counts.
- The Zigbee registry's `office light button` and Raspi's `bathroom fan button` share one IEEE address. It appears once, with its room unassigned. The square display, unnamed Silvercrest valve, Hue Smart button, and second Thread SensorTag also need room confirmation. The hallway living switch is grouped by its apparent physical location while its telemetry tags it as Living room. The Sonos button's Living room assignment is inferred.

## Devices by room

| Room | Device | Type | Model and transport | Cells |
| --- | --- | --- | --- | --- |
| Bathroom | bathroom heat | Radiator valve | SPZB0001 · Zigbee | 2 × AA |
| Bathroom | thingy02 | Weather sensor | Nordic Thingy:53 · Thread | USB-C rechargeable Li-Po |
| Kitchen | kitchen heat | Radiator valve | SPZB0001 · Zigbee | 2 × AA |
| Kitchen | kitchen weather | Weather sensor | WSD500A · Zigbee | 2 × AAA |
| Office | office heat | Radiator valve | SPZB0001 · Zigbee | 2 × AA |
| Office | office heater weather | Weather sensor | TH02Z · Zigbee | 2 × AAA (reported) |
| Office | office switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Office | office weather | Weather sensor | TS0201 · Zigbee | Verify compartment |
| Office | office window left | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Office | office window right | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Office | office window weather | Weather sensor | TS0201 · Zigbee | Verify compartment |
| Office | pc button | Button | WXKG11LM · Zigbee | 1 × CR2032 |
| Living room | living double switch | Light switch | WXKG02LM_rev2 · Zigbee | 1 × CR2032 |
| Living room | living heat | Radiator valve | SPZB0001 · Zigbee | 2 × AA |
| Living room | living heater weather | Weather sensor | WSD500A · Zigbee | 2 × AAA |
| Living room | living weather | Weather sensor | TS0201 · Zigbee | Verify compartment |
| Living room | Livingroom Switch | Light switch | RWL021 · Hue | 1 × CR2450 |
| Living room | sonos button | Button | WXKG12LM · Zigbee | 1 × CR2032 |
| Living room | thingy01 | Weather sensor | Nordic Thingy:53 · Thread | USB-C rechargeable Li-Po |
| Bedroom | bed light button | Button | WXKG11LM · Zigbee | 1 × CR2032 |
| Bedroom | bedroom double switch | Light switch | WXKG07LM · Zigbee | 1 × CR2032 |
| Bedroom | bedroom heat | Radiator valve | SPZB0001 · Zigbee | 2 × AA |
| Bedroom | bedroom heater weather | Weather sensor | WSD500A · Zigbee | 2 × AAA |
| Bedroom | bedroom switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Bedroom | Bedroom Switch | Light switch | RWL021 · Hue | 1 × CR2450 |
| Bedroom | bedroom weather | Weather sensor | WSD500A · Zigbee | 2 × AAA |
| Bedroom | bedroom window | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Bedroom | bedroom window weather | Weather sensor | TS0201 · Zigbee | Verify compartment |
| Hallway | hallway corridor switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Hallway | hallway entrance switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Hallway | hallway living switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Hallway | sensortag01 | Weather sensor | HomeSmartMesh Thread SensorTag · Thread | Verify compartment |
| Hallway | sensortag04 | Weather sensor | HomeSmartMesh Thread SensorTag · Thread | Verify compartment |
| Toilet | toilet switch | Light switch | WXKG03LM_rev2 · Zigbee | 1 × CR2032 |
| Balcony | balcony door | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Balcony | balcony window left | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Balcony | balcony window right | Contact sensor | MCCGQ11LM · Zigbee | 1 × CR1632 |
| Balcony | sensortag03 | Weather sensor | HomeSmartMesh Thread SensorTag · Thread | Verify compartment |
| Unassigned | Hue Smart button 1 | Button | ROM001 · Hue | 1 × CR2032 |
| Unassigned | office light button | Button | WXKG12LM · Zigbee | 1 × CR2032 |
| Unassigned | sensortag02 | Weather sensor | HomeSmartMesh Thread SensorTag · Thread | Verify compartment |
| Unassigned | Unnamed Silvercrest valve | Radiator valve | 368308_2010 · Zigbee | 2 × AA |
| Unassigned | weather squared display | Weather sensor | LCZ030 · Zigbee | 2 × AA (reported) |

## Model references

- [WSD500A reference](https://manuals.plus/ae/3256805686630016)
- [TH02Z reference](https://github.com/andrew-codechimp/HA-Battery-Notes/blob/main/library.md)
- [TS0201_akqdg6g7 reference](https://github.com/Koenkk/zigbee2mqtt/issues/25357)
- [LCZ030 reference](https://github.com/andrew-codechimp/HA-Battery-Notes/blob/main/library.md)
- [SPZB0001 reference](https://eurotronic.org/wp-content/uploads/2024/06/bedienungsanleitung-spirit-zigbee-en.pdf#page=19)
- [368308_2010 reference](https://www.manualslib.com/manual/2340494/Silvercrest-368308-2010.html)
- [WXKG03LM_rev2 reference](https://www.manualslib.com/manual/4166056/Aqara-Wxkg03lm.html)
- [WXKG02LM_rev2 reference](https://cdn.aqara.com/cdn/website/static/lodash-4.17.15/%E6%97%A0%E7%BA%BF%E5%BC%80%E5%85%B3%E8%B4%B4%E5%A2%99%E5%BC%8F%E5%8D%95%E5%8F%8C%E9%94%AE%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf#page=62)
- [WXKG07LM reference](https://www.zigbee2mqtt.io/devices/WXKG07LM.html)
- [WXKG11LM reference](https://www.aqara.com/en/product/wireless-mini-switch/specs/)
- [WXKG12LM reference](https://www.aqara.cn/d6_1_spec)
- [MCCGQ11LM reference](https://cdn.cnbj2.fds.api.mi-img.com/cdn/aqara/website/manuals_en/Door%20and%20Window%20Sensor%20Quick%20Start%20Guide.pdf#page=16)
- [RWL021 reference](https://www.philips-hue.com/de-de/p/hue-dimmschalter--neueste-version-/8719514274617)
- [ROM001 reference](https://www.philips-hue.com/de-de/p/hue-dimmschalter--neueste-version-/8719514274617)
- [thingy53 reference](https://docs.nordicsemi.com/r/bundle/ug_thingy53/page/ug/thingy53/intro/frontpage.html)
- [thread_sensortag reference](https://homesmartmesh.github.io/microcontrollers/nrf52/thread_sensortag/)

## Historical aliases for review

Confirm the installation of these older Zigbee aliases before adding them to the inventory. Raspi also lists seven legacy Simple Mesh aliases whose device identities and battery types need confirmation.

| Alias | IEEE address |
| --- | --- |
| retro light switch | 0x00158d00024b3e45 |
| TV button | 0xccccccfffee20ebd |
| roll button 1 | 0x680ae2fffeac9ea7 |
| roll button 2 | 0x842e14fffe1be08a |
| office button | 0x00158d0001eb81c7 |
| bed nic button | 0x00158d00029078a2 |
| entrance door | 0x00158d000232c52c |
| kitchen window | 0x00158d00041a3b31 |
| bedroom roll | 0x680ae2fffe3ebf5c |
| hallway motion | 0x00158d0002b45474 |
| living motion | 0x00158d0002753dec |
| office motion | 0x680ae2fffe39d18f |
| floody | 0x00158d000255fb8b |
| bedroom heat weather CR | 0x00158d00051e1276 |
| living heat weather CR | 0x00158d0005484ec5 |
| office weather CR | 0x00158d000543fc96 |
| office heat weather CR | 0x00158d00026ecd6a |
| servers weather CR | 0x00158d00051e127b |
| weather round display | 0x804b50fffe07b4c2 |
