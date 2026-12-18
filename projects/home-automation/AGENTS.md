# Home Automation agent entry point

Read the [repository instructions](../../AGENTS.md), [workflow](../../WORKFLOW.md), [workspace map](project.yaml), and [integration scope](spec.md). Check the [open plan index](../../plans/open.md) before resuming.

Model-specific behaviour and lessons are in the [device knowledge base](devices/README.md). Read the model's folder before changing how a device is controlled, and add what you learn.

Use the [system overview](README.md) to find the owner of each component. Keep cross-repository decisions and handoffs here. Follow the owning checkout's instructions for implementation, deployment, and incident records. Keep temporary captures in `.cache/` and original incident evidence in the project Drive home.

For Zigbee packet capture, joining, or reporting diagnostics, start with the [Zigbee investigation workflow](zigbee-investigations.md). Its quick start has a ready capture and decode script. It identifies the sniffer and coordinator hosts, gives a capture and analysis procedure, and defines what to record before closing an investigation.
