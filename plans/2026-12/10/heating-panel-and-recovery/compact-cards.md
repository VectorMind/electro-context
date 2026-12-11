# Compact heating cards

The collapsed card keeps room selection read-only, increases the room pictogram and measured temperature, and groups the target, direction icon, and valve demand beside a separate humidity section. A status dot replaces each age label in the collapsed layout. Green is verified and under 30 seconds old. Grey covers unavailable and older readings, including retained values just after an API restart. Red marks values over an hour old or last known while disconnected. Expanded details show numeric valve demand, timestamps as relative ages, and the temperature, target, humidity and thermostat readings. Existing setpoint controls and window exceptions remain in details.

The circular icon uses the same `pi_heating_demand` metric as the former web panel. The requested valve opening is shown without a numeric label in the collapsed card. An empty circle means 0% and an empty circle with a dash means there is no report. Silent takes each demand observation from an unsolicited report via the passive Zigbee2MQTT extension. The extension scales the SPZB0001's raw 0–255 value to 0–100% as the installed converter does. Unrelated or cached thermostat messages cannot renew the demand's timestamp.

Three humidity icon families cover low, medium, and high in the [choice sheet](../../../../projects/home-automation/humidity-icon-options.svg). The app uses the existing fill-level family while the choice is open.

The compact build was installed on the S24+. The collapsed card was captured on-screen, and the expanded Office card exposed the relative ages and the valve-demand row. The Home Automation extension registry, API snapshot and API event stream were verified on Silent. The API's 25 unit tests, Android's seven unit tests, and both extension tests passed. No live demand reports had arrived when commissioning ended, so the phone showed the unknown ring. The pre-change runtime source and extension are backed up on Silent in `.local/share/home-automation-api/before-valve-demand.gda_qxyh`.

## Heating and Humidity sections

The room temperature remains the headline. Heating shows On, Off, or Unknown, the target with its direction relative to the measured temperature, and the valve demand as both a circle and a percentage. A grayed circle with a diagonal slash and a dash represents a missing valve value. A positive verified demand reports On, zero or a reported valve pause reports Off, and unavailable or aged demand reports Unknown. The heading reflects the reported valve demand, which is an estimate of heating activity.

The target alone gets a freshness dot. It is bright green for a verified value under 30 seconds, dark green for a verified value under an hour, gray for unavailable or older data, and black from 24 hours. Expansion shows the existing target controls and a diagnostics button. The scrollable dialog holds the readings, their ages and the reported valve mode.

Four additional humidity icon sets progress from a dry-air symbol to a filled drop. [Dryness icon choice sheet](../../../../projects/home-automation/humidity-dryness-options.svg)

The S24+ rendered Living room On with a live 14% valve demand and displayed the slashed ring in rooms without a report. The expanded Living room card showed its controls, and the diagnostics button opened a separate dialog with the readings. Android's unit tests and debug build passed.

## Three-column card

The user selected the existing fill-level drop. The left third holds the room pictogram beside the room name, followed by the large measured temperature. The middle holds Heating state, target and its freshness dot, direction, and valve demand. Humidity occupies the right column. Expansion still opens the controls and the diagnostics button.

The Android unit suite and debug build passed. The S24+ rendered the three sections side by side, with Bathroom on one line and Living room wrapping at the word break.

The three-column follow-up adds vertical padding, shows On or Off only when known, removes the valve text caption, and omits the humidity heading. A missing valve value displays the slashed ring alone. The fill-level drop and humidity number are larger. Detailed labels and ages remain in the diagnostics dialog.

The target freshness dot now follows the Target label. Its relative age appears at one minute and uses the existing minute, hour, and day units. The target value and direction are on the next line, followed by the valve ring.
