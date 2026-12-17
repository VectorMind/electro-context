# Floor plan

This folder checks the Home 3D model's floor plan against a lidar map from the robot vacuum and records the flat's measured room sizes. It is the starting point for the versioned home geometry file in the [Home 3D revival plan](../../../plans/2026-12/17/home-3d-revival/plan.md), later step 1.

![Plan view of the flat in the Home 3D viewer orientation. Kitchen and hallway along the top, bedroom top right, living room bottom left with the balcony beyond, WC and bathroom in the middle, corridor and office on the right. Each room shows its robot-measured inner size with the model size in brackets](floor-plan.svg)

## Sources

| Source | What it gives |
| --- | --- |
| Home 3D model `3d_models/home.gltf`, viewer `main` at `b0b0777` | One floor mesh per room, a wall mesh 2.5 m high, and heaters and lights. Rooms are axis-aligned rectangles: one model unit is meant to be one metre |
| Robot map of 2021-03-07 ([copy](robot-map-2021-03-07.png); original `OneDrive/Media/Screenshots/Screenpresso/2021/2021-03-07_10h36_08.png`) | Valetudo web UI of the Xiaomi robot at 10.0.0.16. The map is a lidar occupancy grid with 5 cm cells. The WC and bathroom doors were closed, so those two rooms are missing |

The iRobot bought on 2024-02-12 would give a newer map. No iRobot app screenshot was found by file name in `Pictures/Camera Roll` or `Media/Photos/Phone-Screenshots`. The iRobot app does not show its map scale, so a map from it needs one tape-measured span for scale.

## Method

1. Read the floor meshes of `home.gltf` in world metres and cut the wall mesh at 1 m height to get the plan.
2. Take the robot's wall pixels (dark cells), drop the reflections seen through the open front door, and fit them to the outlines of the model's rooms. The fit solves x and y scale, rotation and offset. The robot sees only the inner faces of walls, so room outlines are the right target, not the wall mesh.
3. Get the true map scale from the grid itself. Colour edges repeat every 2.715 screen pixels on both axes, so one 5 cm cell is 2.715 px and 1 m is 54.3 px.
4. Read wall-to-wall spans along scan lines through open floor, avoiding furniture and door leaves (the diagonal strokes on the map are open doors).

[robot_map_fit.py](robot_map_fit.py) repeats steps 1 to 4 and draws the figure below:

```sh
uv run --with numpy --with scipy --with pillow python robot_map_fit.py <viewer>/3d_models/home.gltf robot-map-2021-03-07.png robot-map-fit.png
```

## Fit

The fit turns the robot map 180° to match the model. Its x and y scales differ by 1.3 %, and the residual rotation is 0.7°. Against the grid scale, one model metre is 1.030 real metres across the width and 1.017 real metres in depth.

![Robot map turned to the viewer orientation with the fitted model walls in red. Blue lines mark each measured span, labelled robot value and model value in brackets](robot-map-fit.png)

## Measured spans

Inner faces in metres. Each span is good to about ±0.07 m: one cell at each end, plus the screenshot's rendering.

| Span | Robot | Model | Robot − model |
| --- | --- | --- | --- |
| Inner width, bedroom wall to kitchen wall | 12.36 | 12.11 | +0.25 |
| Inner depth, living room and kitchen side | 6.80 | 6.81 | −0.01 |
| Inner depth, office and bedroom side | 6.70 | 6.81 | −0.11 |
| Kitchen width × depth | 3.76 × 2.32 | 3.61 × 2.23 | +0.15, +0.09 |
| Hallway width × depth | 4.59 × 2.08 | 4.47 × 2.23 | +0.12, −0.15 |
| Living room width (with window bay) × depth | 5.17 × 4.38 | 5.30 × 4.48 | −0.13, −0.10 |
| WC and bathroom block, living wall to corridor wall | 2.21 | 1.96 | +0.25 |
| Corridor width × length | 0.90 × 2.27 | 1.00 × 2.28 | −0.10, −0.01 |
| Bedroom width × depth | 3.61 × 2.60 | 3.60 × 2.85 | +0.01, −0.25 |
| Office width × depth | 3.61 × 3.98 | 3.60 × 3.85 | +0.01, +0.13 |

## Findings

- The model is a good plan of the flat. Every room is in the right place with the right shape. Most spans agree within 0.15 m and the overall depth within 0.1 m.
- Two errors are larger than the measurement noise:
  - **The WC and bathroom block is about 0.25 m too narrow in the model.** That alone is about the model's whole width shortfall.
  - **The wall between bedroom and office sits about 0.2 m too far into the office.** The real office is about 0.13 m deeper than modelled and the real bedroom about 0.25 m shallower.
- The kitchen and hallway split, and the kitchen counter line, differ by 0.1 to 0.15 m. The robot cannot see under the counters, so it reads the kitchen as only 1.6 m deep.
- The robot passed through these openings: kitchen to hallway, hallway to living room (about 0.8 m wide), hallway to bedroom, corridor to office, and the corridor's open end into the hallway. The front door was open during the scan.
- The 5 cm cell is assumed from Valetudo's Xiaomi map format. The living-room-side depth matching the model within 0.01 m supports it. If the cell were wrong, every robot value would scale by the same factor and the findings about the block and the dividing wall would still hold.

## Next steps

1. Tape-measure three spans to set absolute truth: the inner width through the living room and WC wall, the bedroom depth, and the office depth.
2. Correct `home.blend`: widen the WC and bathroom block, move the bedroom and office wall, and re-export `home.gltf`.
3. Use a newer iRobot map and the same script (with its own crop and scan lines) to check the result.
4. Add door positions and widths to the geometry file from the openings above.
