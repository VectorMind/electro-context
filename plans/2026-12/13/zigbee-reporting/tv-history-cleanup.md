# TV socket history cleanup

Completed on Silent on 2026-12-16. Replaced only measurement `socket`, group `lzig`, name `tv socket` in the range from 2024-05-30 00:00 UTC through 2026-12-16 11:30 UTC, with an exclusive end. The live Influx writer stayed active with its original 12:31:43 CET start.

The original series contained 97,060,440 field values, with 19,412,088 each for power, energy, current, voltage and link quality. The replacement retained 358,934 values across 179,677 points. It stores five-minute power maxima and the last cumulative energy values, plus observations on either side of 210 counter decreases. Empty intervals remain empty. All 15,095 hourly power maxima and last energy readings matched their originals. The before and after counts for recent TV and PC data matched, and the Home API returned recent and one-year socket history. The staging measurement was removed.

The rollback archive is in the Home Automation Drive home under `influx/2026-12-16-tv-history/data/`. The 38 files listed in `SHA256SUMS` passed verification from the Drive copy. They include the original exact-timestamp compressed exports, the rollup, and both export and replacement scripts. The copy was approximately 194 MB including the checksum file. Cutover evidence is stored beside the archive as `live-before.json`, `live-after.json` and `replace-verified.json`.

The `mqtt` bucket TSM data files measured 3.945 GB before deletion, 3.667 GB immediately after verification, and 3.351 GB at the follow-up. This is measured bucket storage while compaction and normal writes run, so the difference is approximate attribution to the TV cleanup.
