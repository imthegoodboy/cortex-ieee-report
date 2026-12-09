# 02 · System architecture

The desktop application consists of an Electron main process and a React renderer. The renderer owns chat presentation and companion rendering. The FastAPI backend accepts requests, manages runs, and coordinates models and tools. In hosted mode, a separate Tool Runner executes eligible device operations on the user's computer.

![Hosted Cortex component architecture](../figures/architecture.svg)

| Layer | Responsibility |
| --- | --- |
| Desktop client | Captures requests, renders streaming responses and actions, and manages desktop process lifecycle through Electron. |
| API and persistence | Serves chat, conversations, voice, and other feature endpoints. Associates run events and stored records with the relevant conversation or account. |
| Agent and providers | Assembles context and available tool schemas, runs the model conversation, and interprets model outputs. |
| Tool registry | Describes and validates tools, applies runtime checks, and dispatches actions through local handlers or remote proxies. |
| Tool Runner | Connects to the hosted backend by WebSocket, reports device capabilities, and returns results from permitted device operations. |
| Data and integrations | Persist application state, supply memory or attachment context, and bridge eligible requests to external services. |

## One text turn

1. The renderer posts to `/api/chat/stream` with the request and conversation context. FastAPI emits server-sent events (SSE) over the response.
2. The agent prepares conversation context and presents eligible tool descriptions to the configured model.
3. If the model requests a tool, Cortex checks the call and dispatches it. A hosted desktop action travels to the Tool Runner through the sidecar connection. The result returns to the agent as a new observation.
4. Text and progress events reach the renderer through SSE as the turn proceeds. The API tracks active runs and exposes a separate interrupt endpoint.

The chat stream carries client-facing events. The sidecar WebSocket serves bidirectional communication between the backend and a device. Realtime voice has its own session and bridge for eligible tools, with companion signals used by the renderer.

## Placement choices

| Configuration | Orchestration | Device operation | Model location |
| --- | --- | --- | --- |
| Local backend | FastAPI on the user's machine | Eligible handlers on the same machine | Depends on provider configuration |
| Hosted application | Hosted FastAPI | Tool Runner on the desktop or supported device client | Depends on the hosted provider configuration |
| Local-model desktop edition | Build details require the edition's implementation evidence | Depends on enabled tools and build | User machine for the selected local model |

A report should state all three placement choices for each experiment. Voice and connected services can introduce their own network traffic.

**Source anchors** — `frontend/electron/main.ts`, `frontend/src/api/chat.ts`, `backend/app/api/chat.py`, `backend/app/api/sidecar.py`, `backend/app/tools/remote_tools.py`, `tool-runner/src/client.py`, and `backend/app/voice/realtime_tool_bridge.py`.
