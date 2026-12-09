# 06 · Realtime voice

The companion mode opens a Cortex voice session and a client WebSocket. The desktop captures microphone input with Web Audio and supplies 24 kHz PCM to the direct voice path. The backend opens a separate OpenAI Realtime WebSocket. The Realtime session handles listening, spoken interaction, and model tool requests. [OpenAI Realtime WebSocket guide](https://developers.openai.com/api/docs/guides/voice-websockets?voice-api=realtime)

| Stage | What to trace |
| --- | --- |
| Capture | Microphone permission, input state, PCM capture, and the client voice session. |
| Turn boundary | Audio buffering and voice activity detection (VAD) govern when input becomes a turn. Interrupt handling also coordinates response cancellation and playback. |
| Response | The server surfaces transcript, status, and audio events. The renderer schedules streamed PCM for playback. |
| Tools | A Realtime tool bridge translates eligible tool schemas, dispatches requested operations, reports progress, and returns results to the voice session. |
| Companion | Playback and companion signals update the visual state. The renderer handles body motion, facial expression, and mouth motion. |

For voice latency, capture the end of the user's spoken turn and the onset of audible playback on the same client clock. Capture a separate checkpoint for the first network audio event so buffering time remains visible. Test a mid-reply interruption and record the time until audio stops. If a tool has already caused a side effect, verify that outcome separately.

The shared voice path requires OpenAI Realtime connectivity. The local-model edition described by the project owner supports a user-selected desktop model. Voice on that edition requires separate evidence, including which service processes the microphone audio and generates speech.

**Source anchors** — `frontend/src/hooks/useVoiceAgent.ts`, `backend/app/api/voice.py`, `backend/app/voice/realtime_direct.py`, and `backend/app/voice/realtime_tool_bridge.py`.
