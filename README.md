# Cortex IEEE Report Study Kit

Cortex is a desktop AI assistant that accepts typed or spoken requests, streams progress, and can operate tools on the user's machine. Its desktop interface includes Misha, an animated VRM companion. The separate desktop edition also connects to a model running on the user's computer, according to the project owner.

This repository gathers short engineering chapters, reusable diagrams, formulas, primary references, and material for writing an IEEE-style paper. Start by tracing a request through the architecture. Then use the evaluation chapter to plan measurements before writing the results section.

## Source baseline

The shared implementation reference is Cortex `allapp` at commit `5567488f9c9971e9d96eb7e22e6c8c2c95c34da2`. Readers with Cortex source access can use the revision and source paths to check implementation details. The local-model feature comes from the project owner's description of a separate desktop edition. Its adapter details and compatibility measurements need evidence from that edition.

## Paper scope

- Explain how the renderer, model, tool registry, and Tool Runner cooperate across execution modes.
- Explain how conversation, live voice, and animation drive the companion interface.
- Describe the local-model connection, the behavior required from a compatible runtime, and how to choose a setup for the user's hardware.
- Compare system behavior with repeatable tasks and record observable outcomes, latency, permission decisions, and resource use.
