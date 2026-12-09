# 04 · Platforms and deployment

| Scope | State at the source baseline |
| --- | --- |
| Windows desktop | Shipped Electron and React application. Hosted desktop builds use a packaged Python Tool Runner, with the agent running in the shared backend. |
| Android | Native Kotlin client on the shared backend. Its foreground device service advertises capabilities and dispatches supported actions. Document Android companion rendering separately from desktop animation. |
| macOS | The shared backend and Tool Runner include POSIX and macOS adaptations. Electron packaging work is tracked separately. Establish feature parity with a tested macOS build before reporting it. |
| Local development | Developers can run FastAPI on the same machine as the desktop UI. Eligible tool operations can execute in the backend process, with model placement determined by provider settings. |

## Hosted topology and transport

The deployment configuration describes a reverse proxy in front of the FastAPI application and PostgreSQL for durable server data. The development configuration can use SQLite. A separate gateway service supports messaging integration. SSE carries streamed chat events and a sidecar WebSocket connects the backend to the desktop Tool Runner or an Android device service.

Device connections send capability updates and use heartbeat and reconnect logic. A missing permission, unavailable device, or unsupported platform can limit the available tools even when the chat API is reachable. Test connection loss, reconnection, and a case where a capability is intentionally absent.

## Reproducibility notes

Record the Cortex revision, client platform and version, backend mode, provider and selected model, Tool Runner version or Android build, and enabled features. Preserve the fixture and success check for each platform comparison. Hosted inference, sidecar execution, and local inference are separate dimensions.

**Source anchors** — `frontend/electron/main.ts`, `tool-runner/README.md`, `tool-runner/src/client.py`, `android/README.md`, `macos/README.md`, `deploy/README.md`, and `backend/app/database/__init__.py`.
