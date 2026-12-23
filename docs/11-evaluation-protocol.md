# 11 · Evaluation protocol

The study measures what Cortex completes, how long it takes, and how its permission and companion surfaces behave. The [fixture tasks](../evaluation/tasks.md) use disposable files, a static local page, and scripted operator input. The [capture templates](../evaluation/README.md) are ready for experiments. The eleven end-to-end tasks await execution. The paper reports [six file trials](../evaluation/file-observations.json), plus [four permission decisions and three animation tests](../evaluation/component-observations.json).

## Research questions

| Question | Comparison | Primary observations |
| --- | --- | --- |
| Can the agent complete defined desktop tasks? | Shared desktop with tools versus the same model and instructions with tools disabled, when available | Final-state task success by family, tool call outcomes, failure categories |
| How does execution placement affect response? | Local backend versus hosted backend with the same provider and similar tool exposure, where feasible | First progress, first visible text, terminal latency, sidecar failures |
| What changes with a model on the device? | Owner-described local-model edition versus a hosted-provider configuration with comparable app settings | Compatibility coverage, final-state success, cold/warm latency, decode throughput if instrumented, RAM/VRAM |
| Does the companion reflect voice and task activity? | Repeated identical utterances and task state transitions in VRM mode | Accepted state sequence, frame-time distribution, audio-to-mouth onset offset |
| Does Cortex enforce user control? | The same scoped action in approved, denied, and cancelled runs | Changed file count, terminal state, permission decisions |

For any deployment comparison that changes both the model and execution topology, report each configuration as observed and give the differences that could affect attribution.

## Procedure

1. Record source revision, app build, OS, CPU/GPU, RAM/VRAM, display rate, runtime and exact model revision, quantization, context size, generation settings, and tool permissions. For a connected sidecar, record its version and placement. Use anonymized configuration IDs.
2. Prepare the fixture once, then reset it and start a fresh conversation before each eligible run. Keep prompt, initial files, browser state, and expected outcome fixed across configurations. Pin tool inventory and input language wherever equivalent. Define any operator response or time limit before collecting data.
3. Plan the number of repetitions and cold/warm definitions in advance. A cold local trial starts with weights unloaded. A warm trial uses a loaded model and a fresh task conversation. Treat OS page cache as a separate factor when it matters. Randomize or counterbalance execution order within task, block by machine, and label network conditions.
4. Measure from a common client-side monotonic clock. Log submit, first progress, first rendered text, and terminal event. Match tool spans by run and tool-call IDs. Sample memory consistently, including during prefill and long context. Capture companion audio and frames on the same timebase. For hosted runs, collect observable endpoint timing and local device memory, leaving unobservable service memory blank.
5. Score acceptance from independent artifacts or observations. Record timeout as a failed eligible run. Use `unsupported` when the configuration lacks a required capability and report support coverage separately. Use `invalid` only for predeclared setup or instrumentation failures, with a documented cause. Preserve all trial rows and choose retry rules before running.
6. Summarize counts, per-family success and uncertainty, p50/p95 latency with denominators, dropouts, and resource-use ranges. Keep cold and warm results visible. List failure categories such as model selection, schema validation, policy denial, tool execution, transport, wrong final state, or timeout. Use the [formula reference](10-mathematical-models.md) for definitions.

## What to report

Include a table with one row per evaluated configuration. Pair success numerators and denominators with latency and hardware data. Present a task-family breakdown before any aggregate. Include one anonymized trace covering prompt, tool call, observable effect, and terminal outcome. For permission cases, verify side effects with file checks. For VRM, show consecutive frames or a timing plot aligned to audio.

Small fixture suites test the exercised flows on the specified builds and environments. Model versions, runtime flags, task mix, browser state, and operator decisions constrain generalization. OSWorld provides a reference for execution-based checks, and any external benchmark score requires its own versioned harness and runs. [OSWorld](https://arxiv.org/abs/2404.07972)
