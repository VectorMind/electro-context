Status: Closed

Closed 2026-12-17: models are sliced and ready. Printing and tap checks need no code change.

# NFC frog test-print implementation

The CAD model scales the lily pad to 45 mm, thickens it by 0.7 mm, joins the source shells and applies a build123d pocket cutter. The editable source and rebuild instructions are in `model-projects/nfc-reader/prototypes/nfc-frog`. The device Drive home contains both STLs under `NFC frog test print`.

Cadcon verified the cutter through STEP and STL round trips. The finished STL re-imported as one watertight 45 × 45 × 16.552 mm body with a 26.0 × 0.60 mm underside recess. PrusaSlicer exported G-code at 0.2 mm layers and flagged the long bridge over the recess in the unsupported run. Its automatic build-plate supports produced zero support toolpaths for this shallow pocket. The physical print, fit and NFC tap are pending.

Print STL SHA-256 `11a573c9e40f30fc79e1746a3c2767a7444de83a39a2469b12df553d289f5835`.

## Supplied Treefrog

The owner provided `treefrog_45_cut.stl`. The follow-up scales the frog uniformly to 30.0 mm wide and joins it to a 34.0 mm diameter, 1.6 mm thick disk. The flat bottom accepts the sticker directly. The frog spans a 16.006 mm radius at the joint and all of that footprint is supported by the disk.

Cadcon passed 7 of 7 checks. The final STL re-imported as a single watertight 34 × 34 × 15.894 mm body and rebuilt with an identical checksum. PrusaSlicer exported a 0.2 mm layer-height slice with supports disabled and no warnings. The physical print and NFC tap remain pending.

`treefrog-nfc-25mm.stl` SHA-256 `eb8e8d2d982ee6dd8ecfcc66ab67efb7f8972982b0c576389a1a57f0bc4dd4aa`.

## 28 mm disk revision

The owner set a 28 mm diameter limit. The current disk is 28.0 mm wide and 1.6 mm thick, with 1.5 mm radial clearance around a centered 25 mm sticker. The frog scales to 25.0 mm wide and spans a 13.360 mm radius at the joint. The final STL re-imported as a single watertight 28 × 28 × 13.453 mm body. PrusaSlicer exported a 0.2 mm layer-height slice with supports disabled and no warnings. The physical print and NFC tap remain pending.

`treefrog-nfc-28mm-base.stl` SHA-256 `91aab7ac2ef1afe953ecbb52aa59ca014409b7621d89b85913d07cca28811347`.

## Owl on the shared 28 mm disk

The supplied `owl.3mf` was scaled uniformly to 27.5 mm at its widest horizontal axis and joined to the same 28 × 1.6 mm disk. The assembled STL re-imported as a single watertight 28 × 28 × 37.480 mm body. PrusaSlicer sliced at 0.2 mm with supports disabled and no warnings. The physical print and NFC tap remain pending.

`owl-nfc-28mm-base.stl` SHA-256 `e80315341c5dfbcfec654e3a860570de8c4055f00a4e6c94e1514dd894dff1f7`.
