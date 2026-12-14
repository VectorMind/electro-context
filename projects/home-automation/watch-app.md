# Home Console watch app

Updated 2026-12-13. The proof of concept covers the user's Android phone and paired Galaxy Watch4 44 mm on One UI 8 Watch and Wear OS 6. Development, installation and testing on the second pair are deferred until the proof of concept is complete. The Home Console repository owns both APKs.

## Connection

`Watch → Wear OS Data Layer → paired Android phone → existing Home API on Silent`

Use the standard Wear OS Data Layer for the proof of concept. It uses Bluetooth when connected and can automatically relay encrypted traffic via Google over Wi-Fi or LTE when Bluetooth is unavailable. The phone handles the Home API request in both cases. Test Bluetooth first with watch Wi-Fi and any watch mobile data off, then test automatic fallback with Bluetooth off and internet access available on both devices. A direct LAN path to the phone is a later option if the standard relay proves inadequate. [Wear OS Data Layer routing](https://developer.android.com/training/wearables/data/overview)

## First proof of concept

Control only **Office main** (`hue:27`), one light listed under Office in the Silent deployment template. Verify the mapping and writable state in the current phone app before the live test. The watch reads reported state and sends explicit On or Off requests. The phone uses the existing lighting command and returns its outcome. Silent remains the source of reported light state and command confirmation. [Silent configuration](https://github.com/HomeSmartMesh/home-automation/blob/main/home-api/config.silent.json) · [Home API lighting contract](https://github.com/HomeSmartMesh/home-automation/tree/main/home-api)

The first installation needs a new phone debug APK with the relay and a separate watch debug APK. Install the phone build first, under the shared phone-test lease. Start by reading the light state, then test On and Off with the phone screen locked. Repeat after idle, from the room where the phone is normally left, and with Bluetooth unavailable but the standard fallback reachable. The initial test uses the existing Silent deployment. [Shared phone lease and deployment record](phone-test-deployment.md)

Home Console owns implementation and the install and debugging workflow. [Watch setup and developer guide](https://github.com/HomeSmartMesh/home-console/blob/main/specification/watch-app.md)
