# Figures

These diagrams are original schematics for the report. Use the SVG files for vector editing and the 300 ppi PNG files for LaTeX or Word. Place text-heavy figures across two columns if a single column makes labels hard to read.

| Figure | Files | Suggested caption |
| --- | --- | --- |
| Hosted architecture | [SVG](architecture.svg) · [PNG](architecture.png) | Hosted Cortex separates agent orchestration from device execution. Chat events stream over HTTP, and the desktop Tool Runner connects by WebSocket. |
| Agent loop | [SVG](agent-loop.svg) · [PNG](agent-loop.png) | A tool request passes through validation and execution before its bounded result enters the next model input. |
| VRM companion | [SVG](vrm-companion.svg) · [PNG](vrm-companion.png) | Companion state selects body motion, and playback context drives mouth weights. The renderer combines these states per frame. |
| Local inference | [SVG](local-inference.svg) · [PNG](local-inference.png) | Reference flow for the local-model edition. A desktop connector exchanges inference requests with a local runtime and passes supported tool requests to Cortex. |

Regenerate with `python figures/render.py` from the repository root using a Python environment with Matplotlib installed. The figures describe component relationships. Timing, response quality, and feature parity require measurements.
