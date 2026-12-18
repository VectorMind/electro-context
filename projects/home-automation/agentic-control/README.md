# Agentic control of the home

Status: running on Silent since 2026-12-18 at `http://10.0.0.91:8094/mcp`. The read tools are checked on the real home. The control tools are tested only against a simulated home so far.

This folder describes how an AI agent could see and control the home. The way in is an MCP server, called **Home MCP**.

- [The MCP surface](mcp-surface.md) describes its tools.
- [Light names](light-names.md) maps the current names to clear ones, and says what to fix before renaming in Hue.
- The code is in [home-automation/home-mcp](https://github.com/HomeSmartMesh/home-automation/tree/main/home-mcp).

## The idea

The Home App is how a person uses the home. Home MCP is how an agent uses it. Both sit on the Home API, and neither is a layer on top of the other.

![People use the Home App, agents use Home MCP, and both work through the same Home API on Silent, which controls the devices.](agent-as-user.svg)

So the agent gets the same view as a person with the app, not the view of a developer with the API:

- **It thinks in rooms.** The Home API lists heating, climate, windows, lights and sockets separately. Home MCP joins them, so "the office" is one thing.
- **It uses the names people use.** "Living room", "Malms" and "Cosy" are valid input. Zigbee addresses, MQTT topics and IDs never appear.
- **It sees a little at a time.** The raw state is 33 KB. The same nine rooms as a short overview take under 1 KB, measured on the live state on 2026-12-18.
- **It hears about problems only when there are some.** A fresh reading is just a value. An old or missing one says so.
- **It learns what really happened.** The Home API already separates a sent command from a confirmed one. Home MCP passes that on in words.

## What it can see and control

![Home MCP covers the whole home, single rooms, lights, heating and Away. An agent with full context covers history, energy, upkeep and repair.](surface-map.svg)

Home MCP is for any agent, including one that knows nothing about this home. It covers what people do daily and stays that small.

History, energy and repair belong to a different kind of agent: one that works in these repositories, knows the devices and uses the Home API directly. Putting that into Home MCP would bring back the detail it is meant to hide.

Sockets can be seen but not switched. One of them powers the Wi-Fi mesh, so switching it off could cut the network the agent is using.

## How a conversation flows

![An agent looks at the home, opens a room if it needs detail, then acts. Clear requests go straight to the action.](zoom-levels.svg)

## Where it runs

Home MCP is its own service, `home-mcp`, next to the Home API on Silent. It only calls the Home API, and has no MQTT, database or device access of its own. Limits, window pauses and confirmation stay in one place, and the app keeps working if Home MCP stops.

It also runs on a PC, against the real Home API or a simulated one. [Instructions](https://github.com/HomeSmartMesh/home-automation/tree/main/home-mcp#test-and-try)

## Beyond MCP

| Idea | Example | Needs |
| --- | --- | --- |
| A skill with household habits | "Film night" means the Malms at 20 % and the ceiling off | A text file, no new tools |
| An agent that checks in by itself | A note in the evening: the kitchen window is still open | A schedule |

Fixed rules such as pausing heating at an open window stay in Home Automation. They must work without an agent.

## Not covered yet

Access control, remote access and connecting cloud agents are left out on purpose. They need their own design before Home MCP is reachable from outside the home network. The earlier adapter plan, `2026-12-18-home-api-mcp-plan.md` in the project's Drive home, has notes on them.
