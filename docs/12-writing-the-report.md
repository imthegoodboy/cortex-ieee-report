# 12 · Writing the IEEE report

Start with the [manuscript source](../paper/main.tex). Use the short chapters to verify implementation details or expand the draft for your institution or venue. [IEEE conference manuscript templates](https://cai.ieee.org/2025/manuscript-templates-for-conference-proceedings/)

| Paper section | Study material and evidence |
| --- | --- |
| Abstract and introduction | Define the desktop task problem, scope, and contributions. Add measured findings after the experiments. [Overview](01-project-overview.md) |
| Related work | Discuss iterative tool use and execution-based benchmarking. Cite the papers for their own contributions. [Reference guide](13-references.md) |
| Architecture | Trace one action from renderer to model to tool and back. Label backend, inference, and tool placement. [Architecture](02-system-architecture.md) · [Agent and tools](03-agent-and-tools.md) |
| Implementation | Explain permission decisions, platform scope, voice, VRM, and local model configuration. [Platform and deployment](04-platforms-and-deployment.md) · [Data flows](05-security-and-data.md) · [Voice](06-realtime-voice.md) · [VRM](07-vrm-companion.md) · [Local connection](08-local-model-connection.md) |
| Method | Describe fixture setup, acceptance checks, experimental configurations, and measurement definitions. [Formulas](10-mathematical-models.md) · [Evaluation](11-evaluation-protocol.md) |
| Results and discussion | Present success counts, latency distributions, memory peaks, and failure modes with configuration and denominators. [Result templates](../evaluation/) |
| Limitations and conclusion | State which builds, tasks, and hardware were exercised. Tie every conclusion to a source trace or an observed result. |

## Evidence to collect before submission

- Record the exact desktop build that exposes the local model feature. Capture its settings, one successful text turn, and the runtime and model revision. Include a tool-call trace only after verifying that capability.
- Complete the fixture runs and record support coverage, run IDs, final-state checks, and failed cases. A successful chat response gives different evidence from a completed tool task.
- If claiming responsiveness or privacy properties, include timed traces and data-flow observations for the tested configuration. Analyze cloud voice and integrations separately from local text inference.
- Name and cite the VRM and clip assets used in any product screenshot. Original architecture, tool flow, companion, and local-inference diagrams are in the [figure index](../figures/).
- Record which version of each web reference you used and replace the draft byline with the actual authors and affiliations. Follow your venue's disclosure and formatting rules.
