# The MCP surface

Status: implemented on 2026-12-18 with FastMCP. Read the [overview](README.md) first.

Home MCP has five tools: two to look, three to act. All example values are made up.

| Tool | Parameters | Home API behind it |
| --- | --- | --- |
| `get_home` | none | `GET /state` |
| `get_room` | `room` | `GET /state` |
| `set_lights` | `room`, `on` or `brightness`, optional `light` | `POST /lighting/commands` |
| `set_heating` | `room`, `target` | `POST /heating/commands`, scope `room` |
| `set_away` | none | `POST /heating/commands`, scope `away` |

## Finding the way around

An agent should be able to act on "make the office cosy" without a discovery call. It gets what it needs on connecting:

- **The tool schema lists the rooms.** `room` is a fixed choice: Living room, Bedroom, Office, Kitchen, Bathroom, Hallway, Corridor, Toilet, Balcony. The list is read from the Home API at startup.
- **The server instructions are a few sentences.** They say what the home has, which presets each room offers, and "start with `get_home` unless the request is already clear".
- **Errors teach.** A wrong name returns the valid ones: *"No light called 'lava lamp' in Office. Lights: Office curtain, Office desk, Office ceiling, Office lamp."*

Home MCP uses tools only. MCP also has resources and prompts, but how they reach the model depends on the client.

## Looking

### `get_home`

The Home screen as text: one entry per room, the weather, and a list of things to know.

```json
{
  "outside": {"temperature_c": 1, "sky": "fog", "daylight": false},
  "rooms": {
    "Living room": {"temperature_c": 20.8, "humidity_pct": 59, "heating": "idle, target 21", "lights": "7 of 9 on"},
    "Kitchen": {"temperature_c": 17.5, "humidity_pct": 63, "heating": "paused, window open, target 20", "lights": "off", "open": ["kitchen window"]},
    "Toilet": {"lights": "off, 1 not reachable"}
  },
  "attention": ["Kitchen: kitchen window open for 40 min, heating paused"]
}
```

### `get_room`

Everything in one room, with the names and presets the agent can use next.

```json
{
  "room": "Office",
  "temperature_c": 19.2,
  "humidity_pct": 58,
  "heating": {"state": "heating", "target_c": 20, "presets": {"Cold": 16, "Cosy": 20, "Warm": 22}},
  "windows": {"office window left": "closed", "office window right": "closed"},
  "lights": {"Office curtain": "50 %", "Office desk": "not reachable", "Office ceiling": "off", "Office lamp": "on"},
  "sockets": {"PC": "94 W"}
}
```

### How values read

| Situation | What the agent sees |
| --- | --- |
| Fresh reading | The value alone |
| Old reading | The value and its age: `"19.2, 3 h ago"` |
| No reading | `"unknown"`, never 0 or "off" |
| Light the bridge cannot reach | `"not reachable"` |
| Heating | `heating` or `idle`, from the valve's reported demand. It means the valve asks for heat, not that the radiator is warm |
| Heating with a window open | `paused`, with the target it will return to |

The rooms differ. Balcony has climate only. Hallway has climate and lights. Corridor and Toilet have lights only, and Corridor's light can be seen but not switched. A room leaves out what it does not have.

## Acting

### `set_lights`

| Request | Call |
| --- | --- |
| "Office lights off" | `room: "Office", on: false` |
| "Dim the Malms to 30" | `room: "Living room", light: "Living Malms", brightness: 30` |
| "All lights off" | `room: "all", on: false` |

`light` takes a light or a group, by its [clean name](light-names.md) or its current one. Upper case and spaces do not matter. Setting a brightness also turns the light on. `all` only switches off, as in the app.

### `set_heating`

`target` is a temperature from 5 to 27 °C in half degrees, or one of the room's presets. Five rooms have heating: Living room, Bedroom, Office, Kitchen and Bathroom. Bathroom has no presets.

With a window open, the Home API accepts the new target and the room stays paused. The answer says both.

### `set_away`

Sets all five radiators to 12 °C, like the Away button. It leaves the lights alone, so "we're leaving" is two calls: `set_away`, and `set_lights` with `all` off.

### What an action returns

Each action waits for the device and reports the outcome with the value before and after:

```json
{"result": "done", "changed": {"Office": {"before": 18, "after": 20}}}
```

| Result | Meaning |
| --- | --- |
| `done` | The device confirmed it |
| `not confirmed` | Sent, but the device has not answered. It may still happen |
| `partly done` | Some devices confirmed. The others are named |
| `not possible` | Nothing changed, with the reason or the unreachable devices |

The value before is what makes "put it back" possible. It matters most for Away, because the Home API has no "back from away".

Lights answer within about 4 seconds. A radiator can take more than 30, because valves sleep to save battery. The tool description says so, so an agent does not send the request again. Home MCP never repeats a command whose answer got lost.

## Trying it out

The surface is good if an agent that has never seen the home handles these without help. The simulated Home API in `home-mcp` is the safe place to try. Change names and descriptions where the agent stumbles. This has not been tried with an agent yet.

| Request | Expected |
| --- | --- |
| "Did I leave anything on?" | `get_home`, one call |
| "Make the living room cosy" | `set_heating`, one call |
| "It's too dark in here, I'm in the office" | `get_room`, then `set_lights` |
| "Why is the kitchen so cold?" | Names the open window and the paused heating |
| "Is the dryer still running?" | `get_room` for Bathroom, answers from the watts |
| "We're leaving" | `set_away` and all lights off |
| "Actually we're staying" | Restores the targets from before |
| "Turn on all the lights" | Explains the limit, offers to go room by room |
| A light does not answer | Says so, and does not claim success |

## Python library

Home MCP uses [FastMCP](https://pypi.org/project/fastmcp/) 4.2.10, pinned. It is familiar, and it leaves room for extensions such as sign-in. It needs Python 3.11 or later, while Silent has 3.10, so `uv` gives the service its own Python 3.12.
