# 03 · Agent and tools

During a typed turn, the agent constructs a model input from conversation context, instructions, and an eligible subset of registered tools. Provider adapters translate the request and response into the agent's internal representation. The next model request can incorporate tool results gathered during the current turn.

![Model and tool execution loop](../figures/agent-loop.svg)

## Tool execution loop

1. Select available tools using registered names, categories, device capabilities, and connected-app state. Compact their model-facing schemas to fit the prompt.
2. Read the model's response. A text response can end the turn. A tool request carries a tool name and structured arguments.
3. Resolve the tool definition, validate arguments against the execution schema, and check prerequisites and permissions. Apply the configured timeout.
4. Dispatch the allowed request to an eligible handler. Collect the result and expose relevant progress to the client.
5. Add a bounded result to model context. Continue until the model answers, the user interrupts, or the run reaches a limit.

The runtime can cancel pending tool tasks on interruption and reuse a successful identical call within the turn where the loop's deduplication logic applies. An interruption can arrive after an application already applied a change. Evaluate observable state after a stop, timeout, or reconnect.

## State and integrations

| Feature | What the implementation does |
| --- | --- |
| Working and session memory | A bounded in-memory cache holds short-lived values. Session memory stores and retrieves conversation turns. |
| Long-term memory | Stores scoped facts and preferences. Retrieval can combine keyword matches with semantic similarity when an embedding client is configured. |
| Schedules | Scheduling tools create and manage future tasks. Persistent automation workers claim due work and prepare dispatch. |
| Connected apps | Provider integrations make eligible external actions available through structured tools. WhatsApp and Telegram also have gateway client paths. |
| Browser and desktop tools | Expose observations and actions appropriate to the active surface. Availability depends on the connected device and its capabilities. |

**Source anchors** — `backend/app/agent/main_agent_loop.py`, `backend/app/tools/registry.py`, `backend/app/tools/register_tools.py`, `backend/app/tools/tool_timeouts.py`, `backend/app/memory/multi_layer_memory.py`, `backend/app/automation/scheduler.py`, and `backend/app/agent/composio_integration.py`.
