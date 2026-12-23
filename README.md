# Cortex IEEE Report Study Kit

Cortex is a desktop AI assistant that accepts typed or spoken requests, streams progress, and can operate tools on the user's machine. Its desktop interface includes Misha, an animated VRM companion. The project owner reports that a separate desktop edition connects to a model running on the user's computer.

Read the [Data Minimization and User Control in Cortex, a Desktop AI Agent for Workflow Automation](output/pdf/Cortex-IEEE-Privacy-and-Automation-Final.pdf) or download the [editable manuscript and study materials](output/Cortex-IEEE-Privacy-and-Automation-Final-Source.zip). The [manuscript directory](paper/) contains the IEEEtran LaTeX source. The [writing guide](docs/12-writing-the-report.md) maps them to the chapters and evidence below.

![Cortex hosted architecture showing the desktop interface, FastAPI agent, Tool Runner, model provider, persistence, and external services](figures/architecture.svg)

## Study chapters

| Topic | Chapters |
| --- | --- |
| System | [01 Project overview](docs/01-project-overview.md) · [02 Architecture](docs/02-system-architecture.md) · [03 Agent and tools](docs/03-agent-and-tools.md) |
| Deployment | [04 Platforms and deployment](docs/04-platforms-and-deployment.md) · [05 Security and data flows](docs/05-security-and-data.md) |
| Companion | [06 Realtime voice](docs/06-realtime-voice.md) · [07 Misha and VRM](docs/07-vrm-companion.md) |
| Local models | [08 Connect a model](docs/08-local-model-connection.md) · [09 Choose a model](docs/09-local-model-recommendations.md) |
| Evaluation | [10 Formulas](docs/10-mathematical-models.md) · [11 Evaluation protocol](docs/11-evaluation-protocol.md) |
| Paper | [12 Writing guide](docs/12-writing-the-report.md) · [13 References](docs/13-references.md) |

The [figure library](figures/) has four original diagrams in SVG and PNG. The [evaluation kit](evaluation/) includes eleven tasks, synthetic fixtures, and templates for recording experiments. The [bibliography](paper/references.bib) can be reused in the manuscript.

## Source baseline

The shared implementation reference is Cortex `allapp` at commit `5567488f9c9971e9d96eb7e22e6c8c2c95c34da2`. Readers with Cortex source access can use the revision and source paths to check implementation details. The local-model feature comes from the project owner's description of a separate desktop edition. Its adapter details and compatibility measurements need evidence from that edition.

The evaluation templates start empty. Fill them using the exact builds, models, and hardware exercised in your study.
