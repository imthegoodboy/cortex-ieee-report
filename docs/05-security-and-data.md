# 05 · Security and data flows

The model proposes tool arguments. Cortex controls execution through the tool registry, permission guards, and the current device context. The permission manager reads trusted application or backend context for Full Control decisions. Model output can express a requested action, while authority comes from the authenticated session and the relevant user settings or device permission.

## Where data can go

| Boundary | Data that may cross | What to verify |
| --- | --- | --- |
| Client → backend | Typed prompts, conversation identifiers, voice input, or selected attachments | Authentication, ownership checks, storage, and retention for the tested path |
| Backend → model provider | Selected history, instructions, tool schemas, eligible observations, and other required inputs | Which inputs actually reach the selected provider and whether a separate embedding or voice service is active |
| Backend ↔ sidecar | Tool requests, device capability updates, and tool results such as a screen observation | Correct device selection, permission enforcement, and disconnect behavior |
| Backend ↔ connected service | Arguments and results for an enabled external action | Account scope, service authorization, and effect confirmation |
| Backend ↔ persistence | Conversation, memory, schedule, and run records. Asset delivery may use a configured third-party store. | Account scoping, redaction, deletion, and which storage paths a build uses |

Desktop authentication is integrated with Clerk. The Android login endpoint verifies Firebase ID tokens. The registry validates structured arguments and enforces prerequisite and permission decisions before dispatch. Capability discovery reflects what the connected device can do, while authorization determines what an action may do in the current context.

## What to demonstrate

- Attempt a tool action denied by the current runtime policy on a harmless test fixture. Record the denial and verify the fixture's state.
- Stop a running turn and record which dispatched operations completed before interruption.
- Inspect redacted traces for a fixture containing a prompt, file, and screen observation. Track which components receive each item.
- For the local-model edition, compare observed egress during local text inference and during workflows that use voice, attachments, or integrations.

**Source anchors** — `backend/app/auth/clerk.py`, `backend/app/api/mobile_auth.py`, `backend/app/api/chat.py`, `backend/app/api/sidecar.py`, `backend/app/tools/permissions.py`, and `backend/app/tools/registry.py`.
