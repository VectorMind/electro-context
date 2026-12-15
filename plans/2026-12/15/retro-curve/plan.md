# Retro light curve phone trial

Bring the approved [interactive curve](../../../../projects/home-automation/.cache/retro-light/curve-simulation.html) into Home Console Lights with the current launcher icon. Home Automation owns interpolation and MQTT confirmation. The phone uses the existing authenticated lighting command path.

Expose one brightness-only row in Office. Its master scales the curve. Expanding it reveals left and right handles and a midpoint that remains interpolated until touched. Send one batch on release and keep individual channels out of the app interface. Office and house power commands continue to cover the existing controllable lights.

For the first trial, map the curve to the verified raw range from 1000 to the existing startup boost of 3000 and assume L1 is the left edge. This keeps preview commands outside the old 800 startup predicate while preserving the original startup rule in `pc_power`. The fitted curve is a preview until the actual lamp order is checked.

## Exit checks

- [x] Replay two and three points, master scaling, retained and offline feedback rejection, and fresh STM32 confirmation. Test midpoint reset on the phone.
- [x] Deploy the Home API and preserve existing Lights and Health data.
- [x] Build and install the signed APK with the latest launcher assets. Verify curve interaction on the shared Galaxy.
- [ ] Confirm the left-to-right physical lamp order and evaluate the first trial's brightness range in the room.
