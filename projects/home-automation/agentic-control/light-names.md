# Light names

Status: proposed names, 2026-12-18. Nothing is renamed in Hue yet.

Home MCP already shows agents the proposed names. Its map, [`lights.toml`](https://github.com/HomeSmartMesh/home-automation/blob/main/home-mcp/lights.toml), is keyed by the light's ID, so it works before, during and after renaming. The current Hue names are accepted too.

## Before renaming anything in Hue

**The wall switches find lights by their Hue name.** `hue.service` has the names in `py/hue/config.json` and `hue.py`. Rename a light it uses and the switch for that room stops working properly. Home 3D also matches lights by name, and a renamed light would stop showing there.

So the order is:

1. Change `hue.service` to use light IDs, and test each wall switch.
2. Change Home 3D to use IDs, or accept that a renamed light is missing there for a while.
3. Rename in the Hue app, in any order and at any pace.

## Proposed names

Each name starts with the room, because Hue and voice assistants show lights from all rooms together.

| ID | Now | Proposed | Wall switch | Home 3D |
| --- | --- | --- | --- | --- |
| `hue:31` | LivingTop1 | Living ceiling 1 | yes | yes |
| `hue:41` | LivingTop2 | Living ceiling 2 | yes | yes |
| `hue:35` | LivingTop3 | Living ceiling 3 | yes | yes |
| `hue:32` | LivingTop4 | Living ceiling 4 | yes | yes |
| `hue:33` | LivingTop5 | Living ceiling 5 | yes | yes |
| `hue:28` | malms 1 | Living Malm 1 | yes | yes |
| `hue:30` | malms 2 | Living Malm 2 | yes | yes |
| `hue:29` | malms 3 | Living Malm 3 | yes | yes |
| `hue:37` | malms 4 | Living Malm 4 | yes | yes |
| `hue:18` | Bed Malm | Bedroom Malm | yes | yes |
| `hue:6` | Bed W | Bedroom middle | yes | yes |
| `hue:19` | Bed N | Bedroom window | yes | yes |
| `hue:27` | office main | Office ceiling | yes | yes |
| `hue:39` | office curtain | Office curtain | yes | no |
| `hue:44` | Office desk | Office desk, no change | no | no |
| `hue:20` | Kitchen | Kitchen ceiling | no | yes |
| `hue:12` | Entrance White 1 | Hallway ceiling 1 | yes | yes |
| `hue:16` | Entrance White 2 | Hallway ceiling 2 | yes | yes |
| `hue:40` | Entrance White 3 | Hallway ceiling 3 | yes | no |
| `hue:36` | Entrance White 4 | Hallway ceiling 4 | yes | no |
| `hue:42` | Entrance White 5 | Hallway ceiling 5 | yes | no |
| `hue:26` | corridor | Corridor ceiling | no | yes |
| `hue:43` | Toilet | Toilet ceiling | no | yes |
| `hue:45` | Toilet1 | Toilet 1 | yes | no |
| `hue:46` | Toilet2 | Toilet 2 | yes | no |
| `hue:23` | Bathroom main | Bathroom ceiling | yes | yes |

Two lamps hang on Zigbee sockets. Their names come from the Home API configuration, not from Hue:

| ID | Now | Proposed |
| --- | --- | --- |
| `poster` | Poster Light | Bedroom poster |
| `office-lifx` | LIFX lamp | Office lamp |

The groups become **Living ceiling** (now Living Top) and **Living Malms** (now Malms).

## Please check

The names come from the current ones and from lamp positions in the Home 3D model, not from looking at the lamps.

- **Bed W and Bed N.** In the model, W hangs in the middle and N nearest the window. If the letters stand for people, names such as "Bedroom left" and "Bedroom right" may suit better.
- **Toilet.** Three lights are configured. The one called "Toilet" was not reachable on 2026-12-18 and no switch uses it. It may be an old bulb that can be removed.
- **Office lamp.** If it has a clear place or shape, "Office floor lamp" or similar is better.

To change a proposal, edit it here and in `lights.toml`, then restart Home MCP.
