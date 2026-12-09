# 01 · Project overview

Cortex is a tool-using AI assistant for desktop tasks. A person types or speaks a request, receives progress in the conversation, and can interrupt a running turn. The assistant can use enabled tools to observe an application, work with files, query a connected service, or schedule a task. Misha, the animated companion, gives voice interaction a character interface.

## Problem and design

Useful desktop tasks often span a browser, native application, and user files. A language model needs current observations, a structured way to request actions, and feedback about their effects. Cortex connects these capabilities through a shared agent, a registry of tools, and a device-side runtime. The client displays responses and tool activity as the work proceeds.

| Capability | Where it fits |
| --- | --- |
| Text conversation and attachments | The chat UI sends requests and streams agent events. Attachments are managed as chat assets with separate upload and retrieval paths. |
| Desktop and browser use | Registered tools request observations and actions on the available browser or desktop surface. |
| Voice and Misha | Realtime voice handles interactive speech, and the companion renderer drives avatar state and animation. |
| Connected services | Connected-app integrations add available actions to the tool surface. Messaging gateways provide service-specific paths. |
| Memory and scheduling | Memory supplies selected prior context. The scheduler handles future work and records its outcome. |
| Local-model connection | The project owner describes this feature in a separate desktop edition. Compatibility depends on the runtime and on whether the workflow needs structured tool calls or additional inputs. |

## Questions for the report

1. How does shared orchestration adapt to tools available on different devices?
2. How do streamed progress, voice, and avatar states support interaction during long-running tasks?
3. How do model placement and tool placement affect task success, latency, and data transfer?

These questions frame the study. Each performance or usability claim needs observations from the evaluated build and workloads.

**Source anchors** — `frontend/src/components/Chat.tsx`, `backend/app/api/chat.py`, `backend/app/main.py`, `backend/app/agent/main_agent_loop.py`, `backend/app/agent/composio_integration.py`, and `frontend/src/companion/`.
