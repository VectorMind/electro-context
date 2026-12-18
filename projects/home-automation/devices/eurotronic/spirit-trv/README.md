# Eurotronic Spirit

Battery radiator valve `SPZB0001`, used over Zigbee in Bathroom, Bedroom, Kitchen and Office.

- [Failure modes](failure-modes.md): how each one is recognised and which recovery worked
- [Rogue heating](rogue-heating.md): heating that nobody asked for, and what the readings do and do not prove

## While a window pauses it

Heat Cut sends `system_mode: off`. Measured on Office on 2026-12-18: the valve then reports a target of 5 °C and closes within 10 s. A new target sent while paused is accepted, the valve stays closed, and `auto` resumes at the new target. Without a new target, `auto` brings back the old one.

## Control

The target is `current_heating_setpoint` and normal operation is `auto`. The [Shelly control page](../../shelly/trv/control.md) lists the differences between the two makes.
